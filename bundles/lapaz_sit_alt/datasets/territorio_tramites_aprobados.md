---
type: "Dataset"
title: "Tramites Territoriales Aprobados"
description: "Capa vectorial territorio:tramites_aprobados de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_territorio_tramites_aprobados"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_territorio_tramites_aprobados)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/territorio_tramites_aprobados/metadata.json"
    title: "Metadatos de territorio:tramites_aprobados en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/territorio_tramites_aprobados/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tramites Territoriales Aprobados"
    alt_label:
      - "territorio:tramites_aprobados"
      - "geodatosbolivia_lapaz_sit_alt_territorio_tramites_aprobados"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_territorio_tramites_aprobados/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 239315
      sha256: "b00b6802dec7dd7e6d49e029101909e70cf4294f330ca18a294dc5e290ca9f7b"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_territorio_tramites_aprobados/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2798215
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_territorio_tramites_aprobados/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 193470
      sha256: "2222937aab85ff712a2b32951b65e7f93c3c7d29d46aa68261034ce649b1aebd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/territorio_tramites_aprobados/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/territorio_tramites_aprobados/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/territorio_tramites_aprobados/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170161, -16.593799, -68.03132, -16.44137]
---

# Tramites Territoriales Aprobados

Capa vectorial territorio:tramites_aprobados de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `territorio:tramites_aprobados`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_territorio_tramites_aprobados`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_territorio_tramites_aprobados)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5455
- **Extensión WGS84:** `[-68.170161, -16.593799, -68.03132, -16.44137]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/territorio_tramites_aprobados/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_territorio_tramites_aprobados) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_territorio_tramites_aprobados`).
[^metadata]: Metadatos de territorio:tramites_aprobados en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/territorio_tramites_aprobados/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/territorio_tramites_aprobados/datapackage.json`).
