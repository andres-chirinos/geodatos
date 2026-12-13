---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó -Lago Poopo"
description: "PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicacion y la información relevante del Lago Poopó, en el marco del Plan Director de la Cuenca del Lago Poopó."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_lago_poopo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_lago_poopo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lago_poopo/metadata.json"
    title: "Metadatos de geonode:lago_poopo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lago_poopo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó -Lago Poopo"
    alt_label:
      - "geonode:lago_poopo"
      - "geodatosbolivia_mmaya_siarh_2_geonode_lago_poopo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_lago_poopo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16743
      sha256: "c912fbcf637713483c6624dc1a4afe2c3092af47bf08e914916a99afea06400d"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_lago_poopo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 35426
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_lago_poopo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27319
      sha256: "e69991f8c5903c5e3af0459e6be86119dc23592b6e7939132211392e75195ff2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lago_poopo/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lago_poopo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lago_poopo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.293694, -19.164697, -66.852634, -18.516921]
---

# Plan Director Cuenca Lago Poopó -Lago Poopo

PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicacion y la información relevante del Lago Poopó, en el marco del Plan Director de la Cuenca del Lago Poopó.

## Ficha técnica

- **Capa original:** `geonode:lago_poopo`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_lago_poopo`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_lago_poopo)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.293694, -19.164697, -66.852634, -18.516921]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lago_poopo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_lago_poopo) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_lago_poopo`).
[^metadata]: Metadatos de geonode:lago_poopo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lago_poopo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lago_poopo/datapackage.json`).
