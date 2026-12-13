---
type: "Dataset"
title: "Certificados Jurisdiccion"
description: "Capa vectorial territorio:certificados_jurisdiccion de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_territorio_certificados_jurisdiccion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_territorio_certificados_jurisdiccion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/territorio_certificados_jurisdiccion/metadata.json"
    title: "Metadatos de territorio:certificados_jurisdiccion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/territorio_certificados_jurisdiccion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Certificados Jurisdiccion"
    alt_label:
      - "territorio:certificados_jurisdiccion"
      - "geodatosbolivia_lapaz_sit_alt_territorio_certificados_jurisdiccion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_territorio_certificados_jurisdiccion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 137741
      sha256: "0f97fb23a50dd5024dce70d0c885ff377585e5a94e01896f1b1d96cc036a5ed2"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_territorio_certificados_jurisdiccion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1252697
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_territorio_certificados_jurisdiccion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 50766
      sha256: "c030e6b5be8d655ce776a5d847bd5bbcd8ae8756841f6d7ac3cb09e12ca63804"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/territorio_certificados_jurisdiccion/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/territorio_certificados_jurisdiccion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/territorio_certificados_jurisdiccion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.302799, -16.661557, -67.736756, -15.895581]
---

# Certificados Jurisdiccion

Capa vectorial territorio:certificados_jurisdiccion de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `territorio:certificados_jurisdiccion`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_territorio_certificados_jurisdiccion`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_territorio_certificados_jurisdiccion)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1503
- **Extensión WGS84:** `[-68.302799, -16.661557, -67.736756, -15.895581]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/territorio_certificados_jurisdiccion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_territorio_certificados_jurisdiccion) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_territorio_certificados_jurisdiccion`).
[^metadata]: Metadatos de territorio:certificados_jurisdiccion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/territorio_certificados_jurisdiccion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/territorio_certificados_jurisdiccion/datapackage.json`).
