---
type: "Dataset"
title: "ubipredioprocesojudicia"
description: "Capa vectorial ubi:ubipredioprocesojudicia de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_ubipredioprocesojudicia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_ubi_ubipredioprocesojudicia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipredioprocesojudicia/metadata.json"
    title: "Metadatos de ubi:ubipredioprocesojudicia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipredioprocesojudicia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ubipredioprocesojudicia"
    alt_label:
      - "ubi:ubipredioprocesojudicia"
      - "geodatosbolivia_lapaz_sit_alt_ubi_ubipredioprocesojudicia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_ubipredioprocesojudicia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 108959
      sha256: "90aed8adaaef1c3395b5b291eea6f1a89958bebc39941dc0f8fd5973d313f2b3"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_ubipredioprocesojudicia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 850689
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_ubipredioprocesojudicia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 83987
      sha256: "8a6833ef6c019b427e301655961c04e3acddc5b0150e272c57703a2fec4c4678"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipredioprocesojudicia/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipredioprocesojudicia/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipredioprocesojudicia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.190736, -16.592629, -68.024691, -16.43002]
---

# ubipredioprocesojudicia

Capa vectorial ubi:ubipredioprocesojudicia de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ubi:ubipredioprocesojudicia`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_ubi_ubipredioprocesojudicia`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_ubipredioprocesojudicia)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 2746
- **Extensión WGS84:** `[-68.190736, -16.592629, -68.024691, -16.43002]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipredioprocesojudicia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_ubi_ubipredioprocesojudicia) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_ubipredioprocesojudicia`).
[^metadata]: Metadatos de ubi:ubipredioprocesojudicia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipredioprocesojudicia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipredioprocesojudicia/datapackage.json`).
