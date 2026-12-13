---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Vía Férrea"
description: "PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra las vias ferreas en la cuenca, en el marco del Plan Director de la Cuenca del Lago Poopó."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_vias_ferreaspoopo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_vias_ferreaspoopo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vias_ferreaspoopo/metadata.json"
    title: "Metadatos de geonode:vias_ferreaspoopo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vias_ferreaspoopo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Vía Férrea"
    alt_label:
      - "geonode:vias_ferreaspoopo"
      - "geodatosbolivia_mmaya_siarh_2_geonode_vias_ferreaspoopo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_vias_ferreaspoopo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15890
      sha256: "b8d9e871b76e15348114e60667198ee3ebe2a4258b6881e13592041ef653e342"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_vias_ferreaspoopo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 34142
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_vias_ferreaspoopo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23616
      sha256: "e877e8a171f1b08d1d64ad5570f093efbf1d284803a9c68690770a73db7dca77"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vias_ferreaspoopo/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vias_ferreaspoopo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vias_ferreaspoopo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.558804, -19.853437, -66.445029, -17.573187]
---

# Plan Director Cuenca Lago Poopó - Vía Férrea

PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra las vias ferreas en la cuenca, en el marco del Plan Director de la Cuenca del Lago Poopó.

## Ficha técnica

- **Capa original:** `geonode:vias_ferreaspoopo`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_vias_ferreaspoopo`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_vias_ferreaspoopo)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-67.558804, -19.853437, -66.445029, -17.573187]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vias_ferreaspoopo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_vias_ferreaspoopo) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_vias_ferreaspoopo`).
[^metadata]: Metadatos de geonode:vias_ferreaspoopo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vias_ferreaspoopo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vias_ferreaspoopo/datapackage.json`).
