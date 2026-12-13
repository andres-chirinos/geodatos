---
type: "Dataset"
title: "Areas Mayores de al Unidad de Bienes Inmuebles"
description: "Capa vectorial ubi:ubiareamayor de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_ubiareamayor"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_ubi_ubiareamayor)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubiareamayor/metadata.json"
    title: "Metadatos de ubi:ubiareamayor en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubiareamayor/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Areas Mayores de al Unidad de Bienes Inmuebles"
    alt_label:
      - "ubi:ubiareamayor"
      - "geodatosbolivia_lapaz_sit_alt_ubi_ubiareamayor"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_ubiareamayor/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3599409
      sha256: "0ffa26164574622e0f928f0336226c2aa77d82af405ec517b87a2f9f950c943a"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_ubiareamayor/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11970983
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_ubiareamayor/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 318472
      sha256: "36220f48a0b75916b002565822adf7aa49aed0e7c745fcccf0ba8361b0afd1ed"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubiareamayor/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubiareamayor/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubiareamayor/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170929, -16.637575, -68.012033, -16.440955]
---

# Areas Mayores de al Unidad de Bienes Inmuebles

Capa vectorial ubi:ubiareamayor de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ubi:ubiareamayor`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_ubi_ubiareamayor`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_ubiareamayor)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 862
- **Extensión WGS84:** `[-68.170929, -16.637575, -68.012033, -16.440955]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubiareamayor/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_ubi_ubiareamayor) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_ubiareamayor`).
[^metadata]: Metadatos de ubi:ubiareamayor en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubiareamayor/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubiareamayor/datapackage.json`).
