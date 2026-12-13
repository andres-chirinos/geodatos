---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Núcleos Educativos"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe la ubicación de los núcleos educativos en la cuenca del rió pampa Huari."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_nucleos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_nucleos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_nucleos/metadata.json"
    title: "Metadatos de geonode:nucleos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_nucleos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Núcleos Educativos"
    alt_label:
      - "geonode:nucleos"
      - "geodatosbolivia_mmaya_siarh_2_geonode_nucleos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_nucleos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2756
      sha256: "253460e3a3617be12abf447f554213c0b240d7765ca8cda165f4ab0a5a55a3be"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_nucleos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6608
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_nucleos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23701
      sha256: "b405ce63934e48fc9582e62200d78e2f4e450762cbd38cf5b69d862d0f0ab154"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_nucleos/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_nucleos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_nucleos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.919409, -19.658956, -65.637, -19.328713]
---

# Plan Director Cuenca Río Pampa Huari – Núcleos Educativos

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe la ubicación de los núcleos educativos en la cuenca del rió pampa Huari.

## Ficha técnica

- **Capa original:** `geonode:nucleos`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_nucleos`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_nucleos)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 29
- **Extensión WGS84:** `[-65.919409, -19.658956, -65.637, -19.328713]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_nucleos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_nucleos) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_nucleos`).
[^metadata]: Metadatos de geonode:nucleos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_nucleos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_nucleos/datapackage.json`).
