---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita -Escorrentía Mes"
description: "PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la información relevante de la escorrentía en la cuenca en el marco del Plan Director de la Cuenca del Río Cotagaita."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_escorrentia_mes_hru"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_escorrentia_mes_hru)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_escorrentia_mes_hru/metadata.json"
    title: "Metadatos de geonode:escorrentia_mes_hru en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_escorrentia_mes_hru/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita -Escorrentía Mes"
    alt_label:
      - "geonode:escorrentia_mes_hru"
      - "geodatosbolivia_mmaya_siarh_2_geonode_escorrentia_mes_hru"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_escorrentia_mes_hru/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 487502
      sha256: "73992b306d112775650c0c173cc7b1738b90ed528f8b9bdf4f00b97f0df917f1"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_escorrentia_mes_hru/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1883924
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_escorrentia_mes_hru/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 240903
      sha256: "48440fbf7d51770891d0d1c3594fe3989bf6ec16327ebedfe82429a0a3854f2b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_escorrentia_mes_hru/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_escorrentia_mes_hru/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_escorrentia_mes_hru/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.370912, -21.375665, -65.415736, -20.295408]
---

# Plan Director Cuenca Río Cotagaita -Escorrentía Mes

PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la información relevante de la escorrentía  en la cuenca en el marco del Plan Director de la Cuenca del Río Cotagaita.

## Ficha técnica

- **Capa original:** `geonode:escorrentia_mes_hru`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_escorrentia_mes_hru`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_escorrentia_mes_hru)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 145
- **Extensión WGS84:** `[-66.370912, -21.375665, -65.415736, -20.295408]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_escorrentia_mes_hru/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_escorrentia_mes_hru) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_escorrentia_mes_hru`).
[^metadata]: Metadatos de geonode:escorrentia_mes_hru en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_escorrentia_mes_hru/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_escorrentia_mes_hru/datapackage.json`).
