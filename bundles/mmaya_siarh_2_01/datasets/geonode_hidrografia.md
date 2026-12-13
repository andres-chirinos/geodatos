---
type: "Dataset"
title: "Plan Director Cuenca Río Guadalquivir - Ríos escala 50000"
description: "PDCR_G (Plan Director de la Cuenca Río Guadalquivir). Muestra la georreferenciación de la Red Hídrica del Plan Director de la Cuenca del Río Guadalquivir."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_hidrografia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_hidrografia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrografia/metadata.json"
    title: "Metadatos de geonode:hidrografia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrografia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Guadalquivir - Ríos escala 50000"
    alt_label:
      - "geonode:hidrografia"
      - "geodatosbolivia_mmaya_siarh_2_geonode_hidrografia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_hidrografia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1208117
      sha256: "4657156427249e93c64a29a2377d06d1463f3b0e86d22f19416506b8c12e9abc"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_hidrografia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2533027
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_hidrografia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 271396
      sha256: "94936a5e45eafc8999d8b9f8f5244e7e9fab4f7173f0f8c94e73307e4ffee47d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrografia/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrografia/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrografia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.046562, -22.055952, -64.404068, -21.216383]
---

# Plan Director Cuenca Río Guadalquivir - Ríos escala 50000

PDCR_G (Plan Director de la Cuenca Río Guadalquivir). Muestra la georreferenciación de la Red Hídrica del Plan Director de la Cuenca del Río Guadalquivir.

## Ficha técnica

- **Capa original:** `geonode:hidrografia`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_hidrografia`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_hidrografia)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1677
- **Extensión WGS84:** `[-65.046562, -22.055952, -64.404068, -21.216383]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrografia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_hidrografia) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_hidrografia`).
[^metadata]: Metadatos de geonode:hidrografia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrografia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrografia/datapackage.json`).
