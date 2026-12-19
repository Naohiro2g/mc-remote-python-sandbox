# www.stuffaboutcode.com
# Raspberry Pi, Minecraft - Create 3D Model from Obj file
# Version 3 - draws complete faces rather than wireframes and uses materials
# rewritten by naohiro2g


import datetime
from pathlib import Path

import param_mc_remote as param
from mc_constants import block, world_info
from mc_remote import Minecraft
from mc_remote.minecraft import BuildMode
from mc_remote.vec3 import Vec3
from objects_config import OBJECTS_CONFIG, ObjectName

ow = world_info.OVERWORLD
BASE_DIR = Path(__file__).resolve().parent


# class to create 3d filled polygons
class MinecraftDrawing:
    def __init__(self, minecraft_connection):
        self.mc = minecraft_connection

    # draw point
    def drawPoint3d(self, x, y, z, blockType):
        if "unity" in param.ADRS_MCR:
            blockType = block.SEA_LANTERN
        self.mc.setBlock(x, y, z, blockType)
        print("x = " + str(x) + ", y = " + str(y) + ", z = " + str(z) + ", blockType = " + str(blockType))

    # draws a face, when passed a collection of vertices which make up a polyhedron
    def drawFace(self, vertices, blockType):
        # get the edges of the face
        edgesVertices = []
        # persist first vertex
        firstVertex = vertices[1]
        # loop through vertices and get edges
        vertexCount = 0
        firstVertex = vertices[0]
        lastVertex = firstVertex
        for vertex in vertices[1:]:
            edgesVertices = edgesVertices + self.getLine(
                lastVertex.x, lastVertex.y, lastVertex.z,
                vertex.x, vertex.y, vertex.z,
            )
            lastVertex = vertex
        # get edge between the last and first vertices
        edgesVertices = edgesVertices + self.getLine(
            lastVertex.x,
            lastVertex.y,
            lastVertex.z,
            firstVertex.x,
            firstVertex.y,
            firstVertex.z,
        )

        # sort edges vertices
        def keyX(point):
            return point.x

        def keyY(point):
            return point.y

        def keyZ(point):
            return point.z

        edgesVertices.sort(key=keyZ)
        edgesVertices.sort(key=keyY)
        edgesVertices.sort(key=keyX)

        # not very performant but wont have gaps between in complex models
        for vertex in edgesVertices:
            vertexCount += 1
            # got 2 vertices, draw lines between them
            if vertexCount > 1:
                self.drawLine(
                    lastVertex.x,
                    lastVertex.y,
                    lastVertex.z,
                    vertex.x,
                    vertex.y,
                    vertex.z,
                    blockType,
                )
                # print("x = " + str(lastVertex.x) + ", y = " + str(lastVertex.y) + ", z = " + str(lastVertex.z)
                #       + " x2 = " + str(vertex.x) + ", y2 = " + str(vertex.y) + ", z2 = " + str(vertex.z))
            # persist the last vertex found
            lastVertex = vertex

    # draw's all the points in a collection of vertices with a block
    def drawVertices(self, vertices, blockType):
        for vertex in vertices:
            self.drawPoint3d(vertex.x, vertex.y, vertex.z, blockType)

    # draw line
    def drawLine(self, x1, y1, z1, x2, y2, z2, blockType):
        self.drawVertices(self.getLine(x1, y1, z1, x2, y2, z2), blockType)

    # returns points on a line
    def getLine(self, x1, y1, z1, x2, y2, z2):
        # return step
        def ZSGN(a):
            if a < 0:
                return -1
            elif a > 0:
                return 1
            elif a == 0:
                return 0

        # list for vertices
        vertices = []
        # if the 2 points are the same, return single vertice
        if x1 == x2 and y1 == y2 and z1 == z2:
            vertices.append(Vec3(x1, y1, z1))
        # else get all points in edge
        else:
            dx = x2 - x1
            dy = y2 - y1
            dz = z2 - z1
            ax = abs(dx) << 1
            ay = abs(dy) << 1
            az = abs(dz) << 1
            sx = ZSGN(dx)
            sy = ZSGN(dy)
            sz = ZSGN(dz)
            x = x1
            y = y1
            z = z1
            # x dominant
            if ax >= max(ay, az):
                yd = ay - (ax >> 1)
                zd = az - (ax >> 1)
                loop = True
                while loop:
                    vertices.append(Vec3(x, y, z))
                    if x == x2:
                        loop = False
                    if yd >= 0:
                        y += sy
                        yd -= ax
                    if zd >= 0:
                        z += sz
                        zd -= ax
                    x += sx
                    yd += ay
                    zd += az
            # y dominant
            elif ay >= max(ax, az):
                xd = ax - (ay >> 1)
                zd = az - (ay >> 1)
                loop = True
                while loop:
                    vertices.append(Vec3(x, y, z))
                    if y == y2:
                        loop = False
                    if xd >= 0:
                        x += sx
                        xd -= ay
                    if zd >= 0:
                        z += sz
                        zd -= ay
                    y += sy
                    xd += ax
                    zd += az
            # z dominant
            elif az >= max(ax, ay):
                xd = ax - (az >> 1)
                yd = ay - (az >> 1)
                loop = True
                while loop:
                    vertices.append(Vec3(x, y, z))
                    if z == z2:
                        loop = False
                    if xd >= 0:
                        x += sx
                        xd -= az
                    if yd >= 0:
                        y += sy
                        yd -= az
                    z += sz
                    xd += ax
                    yd += ay
        return vertices


def load_obj(filename, defaultBlock, materials):
    V = []  # vertex
    T = []  # texcoords
    N = []  # normals
    F = []  # face indexies
    MF = []  # materials to faces

    currentMaterial = defaultBlock
    filename = BASE_DIR / "objects" / filename
    fh = open(filename, encoding="utf-8")
    for line in fh:
        if line[0] == "#":
            continue
        line = line.strip().split(" ")
        if line[0] == "v":  # vertex
            V.append(line[1:])
        elif line[0] == "vt":  # tex-coord
            T.append(line[1:])
        elif line[0] == "vn":  # normal vector
            N.append(line[1:])
        elif line[0] == "f":  # face
            face = line[1:]
            for i, f in enumerate(face):
                face[i] = f.split("/")
                # OBJ indices are 1 based not 0 based hence the -1
                # convert indices to integer
                for j, index in enumerate(face[i]):
                    if index != "":
                        face[i][j] = int(index) - 1
            # append the material currently in use to the face
            F.append(face)
            MF.append(currentMaterial)
        elif line[0] == "usemtl":  # material
            usemtl = line[1]
            if usemtl in materials.keys():
                currentMaterial = materials[usemtl]
            else:
                currentMaterial = defaultBlock
                print(
                    "Warning: Couldn't find '"
                    + str(usemtl)
                    + "' in materials using default"
                )
    return V, T, N, F, MF


# strips the x,y,z co-ords from a vertex line, scales appropriately, rounds and converts to int
def getVertexXYZ(vertexLine, scale, startCoord, swapYZ):
    # convert, round and scale
    if len(vertexLine) == 3:
        i = 0
    else:
        i = 1
    x = int((float(vertexLine[i]) * scale) + 0.5)
    y = int((float(vertexLine[i + 1]) * scale) + 0.5)
    z = int((float(vertexLine[i + 2]) * scale) + 0.5)
    # add startCoord to x,y,z
    x = x + startCoord.x
    y = y + startCoord.y
    z = z + startCoord.z
    # swap y and z coord if needed
    if swapYZ:
        swap = y
        y = z
        z = swap
    return x, y, z


def load_object_conf(object_name: ObjectName, scale_ratio=1):
    obj_conf = OBJECTS_CONFIG[object_name]
    obj_conf["COORDSSCALE"] *= scale_ratio
    vertices, textures, normals, faces, materials = load_obj(
        obj_conf["OBJ_FILE"], obj_conf["DEFAULTBLOCK"], obj_conf["MATERIALS"]
    )
    obj_conf.update(
        {
            "vertices": vertices,
            "textures": textures,
            "normals": normals,
            "faces": faces,
            "materials": materials,
        }
    )
    return obj_conf


def render_object(mc, object_name: ObjectName, scale_ratio, X0=0, Y0=0, Z0=0):
    msg = "start building " + object_name
    mc.postToChat(msg)
    config = load_object_conf(object_name, scale_ratio)
    print(object_name, "loaded in scale", scale_ratio)
    # print("CLEARAREA1", config["CLEARAREA1"].x, config["CLEARAREA1"].y, config["CLEARAREA1"].z)
    # print("CLEARAREA2", config["CLEARAREA2"].x, config["CLEARAREA2"].y, config["CLEARAREA2"].z)

    # # clear a suitably large area
    # for y in range(Y0 + config["CLEARAREA1"].y, Y0 + config["CLEARAREA2"].y + 1, 2):
    #     mc.setBlocks(
    #         X0 + config["CLEARAREA1"].x,
    #         y,
    #         Z0 + config["CLEARAREA1"].z,
    #         X0 + config["CLEARAREA2"].x,
    #         y + 1,
    #         Z0 + config["CLEARAREA2"].z,
    #         block.AIR,
    #     )

    # Create minecraft drawing class
    mcDrawing = MinecraftDrawing(mc)

    # draw the object
    faceCount = 0
    # loop through faces
    for face in config["faces"]:
        faceVertices = []
        # loop through vertex's in face and call drawFace function
        for vertex in face:
            # strip co-ords from vertex line
            # STARTCOOD にx0,y0,z0を加算するように変更
            startcoord = Vec3(X0 + config["STARTCOORD"].x, Y0 + config["STARTCOORD"].y, Z0 + config["STARTCOORD"].z)
            vertexX, vertexY, vertexZ = getVertexXYZ(
                config["vertices"][vertex[0]],
                config["COORDSSCALE"],
                startcoord,
                config["SWAPYZ"],
            )
            faceVertices.append(Vec3(vertexX, vertexY, vertexZ))
        # draw the face
        mcDrawing.drawFace(faceVertices, config["materials"][faceCount][0])
        faceCount += 1
    mc.postToChat("Model complete, www.stuffaboutcode.com")


# main program
if __name__ == "__main__":
    # OBJECT_NAME = "traffic_cone"
    # SCALE_RATIO = 2
    # X0, Y0, Z0 = -33, ow.Y_SEA + 1, 31
    # render_object(mc, object_name=OBJECT_NAME, scale_ratio=SCALE_RATIO, X0=X0, Y0=Y0, Z0=Z0)

    origin = param.BUILD_ORIGIN
    with Minecraft.create(address=param.ADRS_MCR, port=param.PORT_MCR) as mc:
        mc.setDimension("overworld")
        mc.setBuildOrigin(origin.x, origin.y, origin.z)
        mc.setBuildMode(BuildMode.DEBUG)

        print(datetime.datetime.now())
        render_object(mc, object_name="traffic_cone", scale_ratio=1.0, X0=-42, Y0=ow.Y_SEA + 1, Z0=-42)
        render_object(mc, object_name="traffic_cone", scale_ratio=2.0, X0=-33, Y0=ow.Y_SEA + 1, Z0=31)
        render_object(mc, object_name="head", scale_ratio=1.0, X0=15, Y0=ow.Y_SEA + 1, Z0=-15)
        # render_object(mc, object_name="head", scale_ratio=0.5, X0=30, Y0=ow.Y_SEA - 8, Z0=28)
        print(datetime.datetime.now())

