---
type: "Dataset"
title: "Equipamiento Socio Comunitario"
description: "Capa vectorial sit:equipSocioComunitario de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_equipsociocomunitario"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_equipsociocomunitario)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_equipsociocomunitario/metadata.json"
    title: "Metadatos de sit:equipSocioComunitario en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_equipsociocomunitario/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Equipamiento Socio Comunitario"
    alt_label:
      - "sit:equipSocioComunitario"
      - "geodatosbolivia_lapaz_sit_alt_sit_equipsociocomunitario"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_equipsociocomunitario/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 24515
      sha256: "da53fac6f186fc234da475b4a5f1f581ba1c89b8a754f4ab678f1c7cb8274dc2"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_equipsociocomunitario/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 104114
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_equipsociocomunitario/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26183
      sha256: "f89a5a363cfe21e9f9af1abfcf7c54fcbf1513c1e65448cc878483059be782f8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_equipsociocomunitario/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_equipsociocomunitario/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_equipsociocomunitario/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170478, -16.565648, -67.865901, -15.968215]
---

# Equipamiento Socio Comunitario

Capa vectorial sit:equipSocioComunitario de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:equipSocioComunitario`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_equipsociocomunitario`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_equipsociocomunitario)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 238
- **Extensión WGS84:** `[-68.170478, -16.565648, -67.865901, -15.968215]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_equipsociocomunitario/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_equipsociocomunitario) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_equipsociocomunitario`).
[^metadata]: Metadatos de sit:equipSocioComunitario en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_equipsociocomunitario/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_equipsociocomunitario/datapackage.json`).
