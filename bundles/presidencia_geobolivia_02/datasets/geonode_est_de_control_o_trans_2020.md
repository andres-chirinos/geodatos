---
type: "Dataset"
title: "Mapa de ubicación de Estación y Control en Bolivia, Julio 2020"
description: "Este Mapa muestra las ubicaciones de estación y control que se encuentran actualmente en funcionamiento en Bolivia al mes Julio-2020. Muestra también el sistema de cobro en cada estación. Información obtenida de Vías Bolivia."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_est_de_control_o_trans_2020"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_est_de_control_o_trans_2020)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_est_de_control_o_trans_2020/metadata.json"
    title: "Metadatos de geonode:est_de_control_o_trans_2020 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_est_de_control_o_trans_2020/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de ubicación de Estación y Control en Bolivia, Julio 2020"
    alt_label:
      - "geonode:est_de_control_o_trans_2020"
      - "geodatosbolivia_presidencia_geobolivia_geonode_est_de_control_o_trans_2020"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_est_de_control_o_trans_2020/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3508
      sha256: "063fd9ee9c31c25ce3be9195e8efd2e445b82c3d2fc875c07d8aaf6b54f3b06f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_est_de_control_o_trans_2020/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3971
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_est_de_control_o_trans_2020/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21060
      sha256: "05134faa3ccc9587af463a01b92bb7fc6017207931a052e33a48e6283b190dda"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_est_de_control_o_trans_2020/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_est_de_control_o_trans_2020/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_est_de_control_o_trans_2020/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.585591, -22.170361, -62.018204, -16.221681]
---

# Mapa de ubicación de Estación y Control en Bolivia, Julio 2020

Este Mapa muestra las ubicaciones de estación y control que se encuentran actualmente en funcionamiento en Bolivia al mes Julio-2020. Muestra también el sistema de cobro en cada estación. Información obtenida de Vías Bolivia.

## Ficha técnica

- **Capa original:** `geonode:est_de_control_o_trans_2020`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_est_de_control_o_trans_2020`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_est_de_control_o_trans_2020)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-68.585591, -22.170361, -62.018204, -16.221681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_est_de_control_o_trans_2020/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_est_de_control_o_trans_2020) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_est_de_control_o_trans_2020`).
[^metadata]: Metadatos de geonode:est_de_control_o_trans_2020 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_est_de_control_o_trans_2020/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_est_de_control_o_trans_2020/datapackage.json`).
