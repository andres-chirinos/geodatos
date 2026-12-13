---
type: "Dataset"
title: "areamayorbitacora"
description: "Capa vectorial ubi:areamayorbitacora de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_areamayorbitacora"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_ubi_areamayorbitacora)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_areamayorbitacora/metadata.json"
    title: "Metadatos de ubi:areamayorbitacora en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_areamayorbitacora/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "areamayorbitacora"
    alt_label:
      - "ubi:areamayorbitacora"
      - "geodatosbolivia_lapaz_sit_alt_ubi_areamayorbitacora"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_areamayorbitacora/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5209105
      sha256: "03a387eb721c3d4089de390c546403b16050158c845ff6f7a045849f54cc23b6"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_areamayorbitacora/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 154761570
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_areamayorbitacora/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_areamayorbitacora/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_areamayorbitacora/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171016, -16.637575, -68.011973, -16.439118]
---

# areamayorbitacora

Capa vectorial ubi:areamayorbitacora de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ubi:areamayorbitacora`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_ubi_areamayorbitacora`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_areamayorbitacora)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 3724
- **Extensión WGS84:** `[-68.171016, -16.637575, -68.011973, -16.439118]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_areamayorbitacora/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_ubi_areamayorbitacora) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_areamayorbitacora`).
[^metadata]: Metadatos de ubi:areamayorbitacora en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_areamayorbitacora/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_areamayorbitacora/datapackage.json`).
