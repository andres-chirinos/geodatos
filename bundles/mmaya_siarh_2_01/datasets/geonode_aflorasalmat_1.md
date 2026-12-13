---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Afloramiento Salino"
description: "PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la informacion relevante del afloramiento salino en la cuenca Lago Poopó, en el marco del Plan Director de la Cuenca del Lago Poopó."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aflorasalmat_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_aflorasalmat_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aflorasalmat_1/metadata.json"
    title: "Metadatos de geonode:aflorasalmat_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aflorasalmat_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Afloramiento Salino"
    alt_label:
      - "geonode:aflorasalmat_1"
      - "geodatosbolivia_mmaya_siarh_2_geonode_aflorasalmat_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aflorasalmat_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1493827
      sha256: "8922156e87bf11ed50912e1cab4741fbf026b31e7c7658996c4cc8933fee32af"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aflorasalmat_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3433925
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aflorasalmat_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 423652
      sha256: "a97cc3a1371708e5775b0f0b738b0be5a42a9c6a45570ba08f69a8549a08b029"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aflorasalmat_1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aflorasalmat_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aflorasalmat_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.783273, -19.457363, -66.733779, -17.620365]
---

# Plan Director Cuenca Lago Poopó - Afloramiento Salino

PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la informacion relevante del afloramiento salino en la cuenca Lago Poopó, en el marco del Plan Director de la Cuenca del Lago Poopó.

## Ficha técnica

- **Capa original:** `geonode:aflorasalmat_1`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_aflorasalmat_1`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aflorasalmat_1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2029
- **Extensión WGS84:** `[-67.783273, -19.457363, -66.733779, -17.620365]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aflorasalmat_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_aflorasalmat_1) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aflorasalmat_1`).
[^metadata]: Metadatos de geonode:aflorasalmat_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aflorasalmat_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aflorasalmat_1/datapackage.json`).
