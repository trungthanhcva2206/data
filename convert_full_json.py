import osmium
import json

class FullJSONHandler(osmium.SimpleHandler):
    def __init__(self, output_file):
        super(FullJSONHandler, self).__init__()
        self.output_file = output_file
        # Mở file JSON để ghi từng dòng
        self.f = open(self.output_file, "w", encoding="utf-8")

    def close(self):
        self.f.close()

    # Node
    def node(self, n):
        if not n.location.valid():
            return  # bỏ qua node không hợp lệ
        obj = {
            "type": "node",
            "id": n.id,
            "lat": n.location.lat,
            "lon": n.location.lon,
            "tags": dict(n.tags)
        }
        self.f.write(json.dumps(obj, ensure_ascii=False) + "\n")

    # Way
    def way(self, w):
        coords = []
        for n in w.nodes:
            try:
                coords.append([n.lon, n.lat])
            except osmium.InvalidLocationError:
                continue
        if len(coords) == 0:
            return  # bỏ qua way không có tọa độ hợp lệ
        obj = {
            "type": "way",
            "id": w.id,
            "nodes": coords,
            "tags": dict(w.tags)
        }
        self.f.write(json.dumps(obj, ensure_ascii=False) + "\n")

    # Relation
    def relation(self, r):
        members = []
        for m in r.members:
            members.append({
                "type": m.type,
                "ref": m.ref,
                "role": m.role
            })
        obj = {
            "type": "relation",
            "id": r.id,
            "members": members,
            "tags": dict(r.tags)
        }
        self.f.write(json.dumps(obj, ensure_ascii=False) + "\n")


# Đường dẫn file PBF input
pbf_file = r"D:\TestData\vietnam-251026.osm.pbf"

# File JSON output
output_file = r"D:\TestData\vietnam_full_line.json"

# Khởi tạo handler
handler = FullJSONHandler(output_file)

print("Bắt đầu chuyển đổi PBF sang JSON line-by-line...")

# Áp dụng
handler.apply_file(pbf_file, locations=True)

# Đóng file
handler.close()

print("Hoàn tất! File JSON xuất ra:", output_file)
