---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Inventario de Presas"
description: "PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicación y la información relevante de las presas según inventario 2011, en el marco del Plan Director de la Cuenca del Lago Poopó."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_poopo_inventario_de_presas_2011"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_poopo_inventario_de_presas_2011)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_inventario_de_presas_2011/metadata.json"
    title: "Metadatos de geonode:poopo_inventario_de_presas_2011 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_inventario_de_presas_2011/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Inventario de Presas"
    alt_label:
      - "geonode:poopo_inventario_de_presas_2011"
      - "geodatosbolivia_mmaya_siarh_2_geonode_poopo_inventario_de_presas_2011"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_poopo_inventario_de_presas_2011/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4624
      sha256: "faead83678756d6f097fedfd7e3a7b153e0a1e80a30680661b4e46c26c53a4c0"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_poopo_inventario_de_presas_2011/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4674
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_poopo_inventario_de_presas_2011/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21900
      sha256: "4b1509d25fd6bdae82a8b06c09708c28ee32f164c7779760d044121f3435738e"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_inventario_de_presas_2011/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_inventario_de_presas_2011/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_inventario_de_presas_2011/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.4844, -19.4198, -66.6897, -17.2647]
---

# Plan Director Cuenca Lago Poopó - Inventario de Presas

PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicación y la información relevante de las presas según inventario 2011, en el marco del Plan Director de la Cuenca del Lago Poopó.

## Ficha técnica

- **Capa original:** `geonode:poopo_inventario_de_presas_2011`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_poopo_inventario_de_presas_2011`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_poopo_inventario_de_presas_2011)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-67.4844, -19.4198, -66.6897, -17.2647]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_inventario_de_presas_2011/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_poopo_inventario_de_presas_2011) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_poopo_inventario_de_presas_2011`).
[^metadata]: Metadatos de geonode:poopo_inventario_de_presas_2011 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_inventario_de_presas_2011/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_inventario_de_presas_2011/datapackage.json`).
