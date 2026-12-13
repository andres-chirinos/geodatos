---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita – Residuos Sólidos"
description: "PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la información relevante de la generación y disposición final de los residuos generados en la cuenca en el marco del Plan Director de la Cuenca del Río Cotagaita."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_la_basura"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_la_basura)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_la_basura/metadata.json"
    title: "Metadatos de geonode:la_basura en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_la_basura/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita – Residuos Sólidos"
    alt_label:
      - "geonode:la_basura"
      - "geodatosbolivia_mmaya_siarh_2_geonode_la_basura"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_la_basura/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 151893
      sha256: "23819b55d90181a48c05965715bee47dc36a6683a12b503c8b8316d5f0110efe"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_la_basura/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 395848
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_la_basura/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 88884
      sha256: "c3e640e77fed39cb695cb4ba0f4c6d16908d3fb818f7e09183aafec7ef91c688"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_la_basura/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_la_basura/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_la_basura/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.369667, -21.375014, -65.416008, -20.295408]
---

# Plan Director Cuenca Río Cotagaita – Residuos Sólidos

PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra  la información relevante de la generación y disposición final de los residuos generados en la cuenca en el marco del Plan Director de la Cuenca del Río Cotagaita.

## Ficha técnica

- **Capa original:** `geonode:la_basura`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_la_basura`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_la_basura)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-66.369667, -21.375014, -65.416008, -20.295408]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_la_basura/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_la_basura) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_la_basura`).
[^metadata]: Metadatos de geonode:la_basura en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_la_basura/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_la_basura/datapackage.json`).
