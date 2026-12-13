---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Ayllus Potosí"
description: "PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicación y la información relevante de las comunidades familiares originarias (ayllus Potosí ), en el marco del Plan Director de la Cuenca del Lago Poopó."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ayllus_potosicuenca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_ayllus_potosicuenca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ayllus_potosicuenca/metadata.json"
    title: "Metadatos de geonode:ayllus_potosicuenca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ayllus_potosicuenca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Ayllus Potosí"
    alt_label:
      - "geonode:ayllus_potosicuenca"
      - "geodatosbolivia_mmaya_siarh_2_geonode_ayllus_potosicuenca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ayllus_potosicuenca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28032
      sha256: "1deab33f857414cc1e480ca797cef3bae20803293282f6bc01fdad18def7e596"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ayllus_potosicuenca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 66245
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ayllus_potosicuenca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36215
      sha256: "d532c9ad6d8e2d446aedac216eda9d247fe0f501b2799d3f7bf4aafb4cb29f7f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ayllus_potosicuenca/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ayllus_potosicuenca/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ayllus_potosicuenca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.098093, -20.015099, -66.343821, -18.336213]
---

# Plan Director Cuenca Lago Poopó - Ayllus Potosí

PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicación y la información relevante de las comunidades familiares originarias (ayllus Potosí ), en el marco del Plan Director de la Cuenca del Lago Poopó.

## Ficha técnica

- **Capa original:** `geonode:ayllus_potosicuenca`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_ayllus_potosicuenca`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ayllus_potosicuenca)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-67.098093, -20.015099, -66.343821, -18.336213]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ayllus_potosicuenca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_ayllus_potosicuenca) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ayllus_potosicuenca`).
[^metadata]: Metadatos de geonode:ayllus_potosicuenca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ayllus_potosicuenca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ayllus_potosicuenca/datapackage.json`).
