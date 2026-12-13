---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Radio Urbano de la Ciudad de Potosí"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari). Describe la delimitación del radio urbano de la ciudad de potosí."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_radio_urbano"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_radio_urbano)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_radio_urbano/metadata.json"
    title: "Metadatos de geonode:radio_urbano en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_radio_urbano/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Radio Urbano de la Ciudad de Potosí"
    alt_label:
      - "geonode:radio_urbano"
      - "geodatosbolivia_mmaya_siarh_2_geonode_radio_urbano"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_radio_urbano/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7681
      sha256: "76875ecdf15cf9d3d8737b9b181d48da7d31cf1ee1d7d7984297bd8b4178751e"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_radio_urbano/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15155
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_radio_urbano/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20362
      sha256: "5c503668bddba0e7bf65d37d37fdeaf1ce4c39fc6e6f3e57ed86db88fbbc7dfb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_radio_urbano/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_radio_urbano/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_radio_urbano/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.793505, -19.626874, -65.727953, -19.549042]
---

# Plan Director Cuenca Río Pampa Huari – Radio Urbano de la Ciudad de Potosí

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari). Describe la delimitación del radio urbano de la ciudad de potosí.

## Ficha técnica

- **Capa original:** `geonode:radio_urbano`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_radio_urbano`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_radio_urbano)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.793505, -19.626874, -65.727953, -19.549042]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_radio_urbano/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_radio_urbano) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_radio_urbano`).
[^metadata]: Metadatos de geonode:radio_urbano en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_radio_urbano/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_radio_urbano/datapackage.json`).
