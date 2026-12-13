---
type: "Dataset"
title: "Fiscalizacion denuncias"
description: "Capa vectorial fiscalizacion:denuncias2 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_fiscalizacion_denuncias2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_fiscalizacion_denuncias2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/fiscalizacion_denuncias2/metadata.json"
    title: "Metadatos de fiscalizacion:denuncias2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/fiscalizacion_denuncias2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Fiscalizacion denuncias"
    alt_label:
      - "fiscalizacion:denuncias2"
      - "geodatosbolivia_lapaz_sit_alt_fiscalizacion_denuncias2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_fiscalizacion_denuncias2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 107709
      sha256: "c460f164280a1f466564c85d7e29dd652d206cefdd0f4b87479a3a79f68fd2b1"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_fiscalizacion_denuncias2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1175155
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_fiscalizacion_denuncias2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 56036
      sha256: "a21459f60c360de18850d8fdb652914e315149cf3cad980e9352177cb4db6d90"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/fiscalizacion_denuncias2/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/fiscalizacion_denuncias2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/fiscalizacion_denuncias2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.168127, -16.600052, -68.031976, -16.451612]
---

# Fiscalizacion denuncias

Capa vectorial fiscalizacion:denuncias2 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `fiscalizacion:denuncias2`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_fiscalizacion_denuncias2`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_fiscalizacion_denuncias2)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1232
- **Extensión WGS84:** `[-68.168127, -16.600052, -68.031976, -16.451612]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/fiscalizacion_denuncias2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_fiscalizacion_denuncias2) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_fiscalizacion_denuncias2`).
[^metadata]: Metadatos de fiscalizacion:denuncias2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/fiscalizacion_denuncias2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/fiscalizacion_denuncias2/datapackage.json`).
