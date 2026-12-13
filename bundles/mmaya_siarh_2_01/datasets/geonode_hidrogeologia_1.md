---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Hidrogeología"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la información relevante de la hidrogeologia, en el marco del Plan Director de la Cuenca Río Mizque."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrogeologia_1/metadata.json"
    title: "Metadatos de geonode:hidrogeologia_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrogeologia_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Hidrogeología"
    alt_label:
      - "geonode:hidrogeologia_1"
      - "geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 389439
      sha256: "2a449e5c9e6a0232109d520d88a3a6d82302e0578ea2ce190387a6bf2455cdca"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 725776
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 64496
      sha256: "73eb0553aab71f82832be1037f5afdfc39db7ce9774a8f1d349994d2f673cebf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrogeologia_1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrogeologia_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrogeologia_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.791863, -18.734165, -64.111134, -17.490287]
---

# Plan Director Cuenca Río Mizque - Hidrogeología

PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la información relevante de la hidrogeologia, en el marco del Plan Director de la Cuenca Río Mizque.

## Ficha técnica

- **Capa original:** `geonode:hidrogeologia_1`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia_1`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia_1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-65.791863, -18.734165, -64.111134, -17.490287]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrogeologia_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia_1) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia_1`).
[^metadata]: Metadatos de geonode:hidrogeologia_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrogeologia_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrogeologia_1/datapackage.json`).
