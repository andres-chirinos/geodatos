---
type: "Dataset"
title: "Plan Director Cuenca Río Yapacaní – Establecimientos de Salud"
description: "PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la ubicación y la información relevante de Establecimientos salud, en el marco del Plan Director de la Cuenca del Río Yapacaní."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_salud_1/metadata.json"
    title: "Metadatos de geonode:establecimientos_salud_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_salud_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Yapacaní – Establecimientos de Salud"
    alt_label:
      - "geonode:establecimientos_salud_1"
      - "geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4887
      sha256: "654a353d2c8734533bb0d5b9922c7b425870a8d5e74e0d9bcb0493f94b03ac9a"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10316
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21709
      sha256: "ee32a3fe98b8e32bf4473ccb642eacb9224950a7762f522d3af91584dea95723"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_salud_1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_salud_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_salud_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.295, -18.488, -63.504, -16.696]
---

# Plan Director Cuenca Río Yapacaní – Establecimientos de Salud

PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la ubicación y la información relevante de Establecimientos salud, en el marco del Plan Director de la Cuenca del Río Yapacaní.

## Ficha técnica

- **Capa original:** `geonode:establecimientos_salud_1`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud_1`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud_1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 31
- **Extensión WGS84:** `[-64.295, -18.488, -63.504, -16.696]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_salud_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud_1) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud_1`).
[^metadata]: Metadatos de geonode:establecimientos_salud_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_salud_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_salud_1/datapackage.json`).
