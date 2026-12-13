---
type: "Dataset"
title: "Sectores para la programación de levantamientos catastrales"
description: "Sectores para la programación de levantamientos catastrales."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_sectoresprogramacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_sectoresprogramacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_sectoresprogramacion/metadata.json"
    title: "Metadatos de catastro:sectoresprogramacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_sectoresprogramacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sectores para la programación de levantamientos catastrales"
    alt_label:
      - "catastro:sectoresprogramacion"
      - "geodatosbolivia_lapaz_sit_alt_catastro_sectoresprogramacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_sectoresprogramacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 42772
      sha256: "8472aa1a906054c6893cbfe6ed79216e75f17f2495183088bd8a005aad6dbdde"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_sectoresprogramacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 161018
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_sectoresprogramacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 47315
      sha256: "606834e3bc23e5e32fb0020ddaa5a1631e851ed8dae3aa0b4fb8cdf8b3397048"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_sectoresprogramacion/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_sectoresprogramacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_sectoresprogramacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170932, -16.546843, -68.026499, -16.442802]
---

# Sectores para la programación de levantamientos catastrales

Sectores para la programación de levantamientos catastrales.

## Ficha técnica

- **Capa original:** `catastro:sectoresprogramacion`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_sectoresprogramacion`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_sectoresprogramacion)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 230
- **Extensión WGS84:** `[-68.170932, -16.546843, -68.026499, -16.442802]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_sectoresprogramacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_sectoresprogramacion) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_sectoresprogramacion`).
[^metadata]: Metadatos de catastro:sectoresprogramacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_sectoresprogramacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_sectoresprogramacion/datapackage.json`).
