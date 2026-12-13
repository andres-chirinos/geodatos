---
type: "Dataset"
title: "Lotes catastro según estados"
description: "Capa vectorial catastro:lotesestados_SC de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_lotesestados_sc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_lotesestados_sc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lotesestados_sc/metadata.json"
    title: "Metadatos de catastro:lotesestados_SC en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lotesestados_sc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Lotes catastro según estados"
    alt_label:
      - "catastro:lotesestados_SC"
      - "geodatosbolivia_lapaz_sit_alt_catastro_lotesestados_sc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_lotesestados_sc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20993235
      sha256: "c60564edcaa717c2c5a8bafd4a62d0cbb20496273579ed797891be64df7a7641"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_lotesestados_sc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 99940910
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_lotesestados_sc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6362624
      sha256: "094e6e21d703ddaac4bdbf49af83cf0b92141a161204c18ed1c27747f0a92de6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lotesestados_sc/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lotesestados_sc/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lotesestados_sc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170934, -16.608152, -68.003097, -16.046372]
---

# Lotes catastro según estados

Capa vectorial catastro:lotesestados_SC de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `catastro:lotesestados_SC`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_lotesestados_sc`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_lotesestados_sc)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 100000
- **Extensión WGS84:** `[-68.170934, -16.608152, -68.003097, -16.046372]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lotesestados_sc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_lotesestados_sc) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_lotesestados_sc`).
[^metadata]: Metadatos de catastro:lotesestados_SC en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lotesestados_sc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_lotesestados_sc/datapackage.json`).
