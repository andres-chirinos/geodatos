---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Proyectos Hidroelectricos"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la ubicacion y la información relevante de proyectos hidroelectricos, en el marco del Plan Director de la Cuenca Río Mizque."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proyhidroelectricosrg"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_proyhidroelectricosrg)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyhidroelectricosrg/metadata.json"
    title: "Metadatos de geonode:proyhidroelectricosrg en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyhidroelectricosrg/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Proyectos Hidroelectricos"
    alt_label:
      - "geonode:proyhidroelectricosrg"
      - "geodatosbolivia_mmaya_siarh_2_geonode_proyhidroelectricosrg"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proyhidroelectricosrg/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3083
      sha256: "7de102f295bb54c9acd21bb6ab200ab7a5f117f7b2fa9e531fa41c05a9d84ddd"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proyhidroelectricosrg/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2069
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proyhidroelectricosrg/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18830
      sha256: "d0b1e60e2af3fceeba9837a72075db39ff10512f211fdca4e6f7648e9be7d569"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyhidroelectricosrg/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyhidroelectricosrg/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyhidroelectricosrg/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.228302, -19.056667, -63.520833, -18.514444]
---

# Plan Director Cuenca Río Mizque - Proyectos Hidroelectricos

PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la ubicacion y la información relevante de proyectos hidroelectricos, en el marco del Plan Director de la Cuenca Río Mizque.

## Ficha técnica

- **Capa original:** `geonode:proyhidroelectricosrg`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_proyhidroelectricosrg`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proyhidroelectricosrg)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-65.228302, -19.056667, -63.520833, -18.514444]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyhidroelectricosrg/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_proyhidroelectricosrg) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proyhidroelectricosrg`).
[^metadata]: Metadatos de geonode:proyhidroelectricosrg en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyhidroelectricosrg/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyhidroelectricosrg/datapackage.json`).
