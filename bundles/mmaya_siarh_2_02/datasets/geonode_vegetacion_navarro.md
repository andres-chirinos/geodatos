---
type: "Dataset"
title: "Plan Director Cuenca Río Yapacaní - Vegetación Potencial en la Cuenca"
description: "PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la información relevante de la vegetación potencial en la cuenca en el marco del Plan Director de la Cuenca del Río Yapacaní."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_vegetacion_navarro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_vegetacion_navarro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vegetacion_navarro/metadata.json"
    title: "Metadatos de geonode:vegetacion_navarro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vegetacion_navarro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Yapacaní - Vegetación Potencial en la Cuenca"
    alt_label:
      - "geonode:vegetacion_navarro"
      - "geodatosbolivia_mmaya_siarh_2_geonode_vegetacion_navarro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_vegetacion_navarro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 630801
      sha256: "a91f318a44a35d99e3e2c5e16c1b6f773c9503ba932be723347b744042ab38c0"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_vegetacion_navarro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1358876
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_vegetacion_navarro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 142599
      sha256: "147fadb64d444538ca2228fc8b69c025086ad30314106b52f14f6bc2f216349f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vegetacion_navarro/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vegetacion_navarro/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vegetacion_navarro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.488274, -18.554223, -63.466015, -15.969997]
---

# Plan Director Cuenca Río Yapacaní - Vegetación Potencial en la Cuenca

PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la información relevante de la vegetación potencial en la cuenca en el marco del Plan Director de la Cuenca del Río Yapacaní.

## Ficha técnica

- **Capa original:** `geonode:vegetacion_navarro`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_vegetacion_navarro`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_vegetacion_navarro)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 43
- **Extensión WGS84:** `[-64.488274, -18.554223, -63.466015, -15.969997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vegetacion_navarro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_vegetacion_navarro) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_vegetacion_navarro`).
[^metadata]: Metadatos de geonode:vegetacion_navarro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vegetacion_navarro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vegetacion_navarro/datapackage.json`).
