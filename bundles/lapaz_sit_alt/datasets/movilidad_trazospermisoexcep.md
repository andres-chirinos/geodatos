---
type: "Dataset"
title: "TrazosPermisoExcep"
description: "Capa vectorial movilidad:TrazosPermisoExcep de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_movilidad_trazospermisoexcep"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_movilidad_trazospermisoexcep)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_trazospermisoexcep/metadata.json"
    title: "Metadatos de movilidad:TrazosPermisoExcep en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_trazospermisoexcep/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "TrazosPermisoExcep"
    alt_label:
      - "movilidad:TrazosPermisoExcep"
      - "geodatosbolivia_lapaz_sit_alt_movilidad_trazospermisoexcep"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_movilidad_trazospermisoexcep/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2270
      sha256: "fd586d7084e0aaaace6ba20fe097ae35126afdc90e90b89c14109ac12f4db66a"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_movilidad_trazospermisoexcep/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1077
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_trazospermisoexcep/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_trazospermisoexcep/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_trazospermisoexcep/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.128854, -16.514742, -68.127779, -16.514041]
---

# TrazosPermisoExcep

Capa vectorial movilidad:TrazosPermisoExcep de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `movilidad:TrazosPermisoExcep`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_movilidad_trazospermisoexcep`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_movilidad_trazospermisoexcep)[^archive]
- **Fecha de archivado:** `2026-12-10`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-68.128854, -16.514742, -68.127779, -16.514041]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_trazospermisoexcep/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_movilidad_trazospermisoexcep) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_movilidad_trazospermisoexcep`).
[^metadata]: Metadatos de movilidad:TrazosPermisoExcep en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_trazospermisoexcep/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_trazospermisoexcep/datapackage.json`).
