---
type: "Dataset"
title: "inscripcion_nacimiento_oep2017"
description: "Capa vectorial geonode:inscripcion_nacimiento_oep2017 de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_inscripcion_nacimiento_oep2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_inscripcion_nacimiento_oep2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inscripcion_nacimiento_oep2017/metadata.json"
    title: "Metadatos de geonode:inscripcion_nacimiento_oep2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inscripcion_nacimiento_oep2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "inscripcion_nacimiento_oep2017"
    alt_label:
      - "geonode:inscripcion_nacimiento_oep2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_inscripcion_nacimiento_oep2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_inscripcion_nacimiento_oep2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1759221
      sha256: "fcc75d70cfc2bb2b596bf30c2c45ae9c5671b07e280f13be0ea4c55a6617d2b3"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_inscripcion_nacimiento_oep2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4918666
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_inscripcion_nacimiento_oep2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 191225
      sha256: "49eadfc640f984088ff028ed99d0c1c80b9cc75a1482a9d7ed8cd8593cdea42f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inscripcion_nacimiento_oep2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inscripcion_nacimiento_oep2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inscripcion_nacimiento_oep2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# inscripcion_nacimiento_oep2017

Capa vectorial geonode:inscripcion_nacimiento_oep2017 de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:inscripcion_nacimiento_oep2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_inscripcion_nacimiento_oep2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_inscripcion_nacimiento_oep2017)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inscripcion_nacimiento_oep2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_inscripcion_nacimiento_oep2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_inscripcion_nacimiento_oep2017`).
[^metadata]: Metadatos de geonode:inscripcion_nacimiento_oep2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inscripcion_nacimiento_oep2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inscripcion_nacimiento_oep2017/datapackage.json`).
