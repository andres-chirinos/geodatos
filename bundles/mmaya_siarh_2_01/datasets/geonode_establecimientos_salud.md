---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita – Establecimientos de Salud"
description: "PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la ubicación y la información relevante de Establecimientos salud en el marco del Plan Director de la Cuenca del Río Cotagaita."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_salud/metadata.json"
    title: "Metadatos de geonode:establecimientos_salud en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_salud/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita – Establecimientos de Salud"
    alt_label:
      - "geonode:establecimientos_salud"
      - "geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4667
      sha256: "7a9558c2eb164f8429451f398a545c8338648c98298ff4040d5228ac9cd2e896"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8728
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21651
      sha256: "88ded5f072a08c1f55dc655d20d5071ff55d21aafc747a45f1bc79d8af178bfe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_salud/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_salud/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_salud/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.221, -21.269, -65.472, -20.61]
---

# Plan Director Cuenca Río Cotagaita – Establecimientos de Salud

PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la ubicación y la información relevante de Establecimientos  salud en el marco del Plan Director de la Cuenca del Río Cotagaita.

## Ficha técnica

- **Capa original:** `geonode:establecimientos_salud`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 26
- **Extensión WGS84:** `[-66.221, -21.269, -65.472, -20.61]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_salud/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_salud`).
[^metadata]: Metadatos de geonode:establecimientos_salud en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_salud/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_salud/datapackage.json`).
