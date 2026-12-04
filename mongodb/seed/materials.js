const database = db.getSiblingDB("restock_mongo");
const materials = database.getCollection("materials");

materials.deleteMany({});

const now = new Date();

materials.insertMany([
  {
    _id: ObjectId("66f100000000000000000001"),
    name: "Polietileno de alta densidad (HDPE)",
    category: "Plásticos",
    description:
      "Excedente de HDPE en pellets, apto para extrusión e inyección.",
    status: "ACTIVE",
    created_at: now,
    updated_at: now,
  },
  {
    _id: ObjectId("66f100000000000000000002"),
    name: "Polietileno de baja densidad (LDPE)",
    category: "Plásticos",
    description:
      "LDPE recuperado de film industrial, disponible en pacas.",
    status: "ACTIVE",
    created_at: now,
    updated_at: now,
  },
  {
    _id: ObjectId("66f100000000000000000003"),
    name: "Polipropileno (PP)",
    category: "Plásticos",
    description:
      "PP molido proveniente de scrap de inyección, color natural.",
    status: "ACTIVE",
    created_at: now,
    updated_at: now,
  },
  {
    _id: ObjectId("66f100000000000000000004"),
    name: "PET",
    category: "Plásticos",
    description:
      "PET post-industrial en hojuela, ideal para nuevas aplicaciones.",
    status: "ACTIVE",
    created_at: now,
    updated_at: now,
  },
  {
    _id: ObjectId("66f100000000000000000005"),
    name: "Acrilonitrilo butadieno estireno (ABS)",
    category: "Plásticos",
    description:
      "ABS de scrap electrónico triturado, disponible para reprocesamiento.",
    status: "ACTIVE",
    created_at: now,
    updated_at: now,
  },
  {
    _id: ObjectId("66f100000000000000000006"),
    name: "Aluminio",
    category: "Metales",
    description:
      "Perfil de aluminio de excedente industrial, libre de pintura.",
    status: "ACTIVE",
    created_at: now,
    updated_at: now,
  },
]);

materials.createIndex({ name: 1 }, { unique: true });
materials.createIndex({ category: 1 });

print(
  "Seed de MongoDB aplicado: " +
    materials.countDocuments() +
    " materiales en restock_mongo.materials"
);
