---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Centros de Salud"
description: "PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicación y la información relevante de los centro de salud, en el marco del Plan Director de la Cuenca del Lago Poopó."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_centros_de_salud_poopo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_centros_de_salud_poopo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_de_salud_poopo/metadata.json"
    title: "Metadatos de geonode:centros_de_salud_poopo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_de_salud_poopo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Centros de Salud"
    alt_label:
      - "geonode:centros_de_salud_poopo"
      - "geodatosbolivia_mmaya_siarh_2_geonode_centros_de_salud_poopo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_centros_de_salud_poopo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10061
      sha256: "a7aa073eb56fc3d9a3fa38974c0c842ce11568b5fd0d3b16ae969584b27c0f4c"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_centros_de_salud_poopo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 40335
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_centros_de_salud_poopo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26817
      sha256: "3bc0aacc3df256cc1b632b563578e92c25c9cdd854fe90a3a5fabd4958ae9f0d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_de_salud_poopo/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_de_salud_poopo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_de_salud_poopo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.956505, -19.705213, -66.650409, -17.173193]
---

# Plan Director Cuenca Lago Poopó - Centros de Salud

PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicación y la información relevante de los centro de salud, en el marco del Plan Director de la Cuenca del Lago Poopó.

## Ficha técnica

- **Capa original:** `geonode:centros_de_salud_poopo`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_centros_de_salud_poopo`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_centros_de_salud_poopo)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 105
- **Extensión WGS84:** `[-67.956505, -19.705213, -66.650409, -17.173193]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_de_salud_poopo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_centros_de_salud_poopo) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_centros_de_salud_poopo`).
[^metadata]: Metadatos de geonode:centros_de_salud_poopo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_de_salud_poopo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_de_salud_poopo/datapackage.json`).
