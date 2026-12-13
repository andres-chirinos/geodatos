---
type: "Dataset"
title: "Plan Director Cuenca Río Cachimayu - Microcuencas"
description: "PDCRCa (Plan Director de la Cuenca Río Yapacani). Muestra las microcuencas y la informacion relevante, en el marco del Plan Director Cuenca Rio Cachimayu."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cachimayu_microcuencas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cachimayu_microcuencas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayu_microcuencas/metadata.json"
    title: "Metadatos de geonode:cachimayu_microcuencas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayu_microcuencas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cachimayu - Microcuencas"
    alt_label:
      - "geonode:cachimayu_microcuencas"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cachimayu_microcuencas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cachimayu_microcuencas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 549752
      sha256: "4a4c9e3356030808216cdb27205f340fa048977e8fb2d45781dd2136c412d776"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cachimayu_microcuencas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1788338
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cachimayu_microcuencas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 103378
      sha256: "200e81bf80f0f204d1cd6816d746321979cb125ca369bc7797ee0b38fedc78d1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayu_microcuencas/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayu_microcuencas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayu_microcuencas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.861014, -19.313332, -65.16711, -18.701649]
---

# Plan Director Cuenca Río Cachimayu - Microcuencas

PDCRCa (Plan Director de la Cuenca Río Yapacani). Muestra las microcuencas y la informacion relevante, en el marco del Plan Director Cuenca Rio Cachimayu.

## Ficha técnica

- **Capa original:** `geonode:cachimayu_microcuencas`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cachimayu_microcuencas`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cachimayu_microcuencas)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 57
- **Extensión WGS84:** `[-65.861014, -19.313332, -65.16711, -18.701649]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayu_microcuencas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cachimayu_microcuencas) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cachimayu_microcuencas`).
[^metadata]: Metadatos de geonode:cachimayu_microcuencas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayu_microcuencas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayu_microcuencas/datapackage.json`).
