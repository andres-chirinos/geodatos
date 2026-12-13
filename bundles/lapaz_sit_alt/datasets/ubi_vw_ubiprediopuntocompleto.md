---
type: "Dataset"
title: "Vw_UbiPredioPuntoCompleto"
description: "Capa vectorial ubi:Vw_UbiPredioPuntoCompleto de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_vw_ubiprediopuntocompleto"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_ubi_vw_ubiprediopuntocompleto)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_vw_ubiprediopuntocompleto/metadata.json"
    title: "Metadatos de ubi:Vw_UbiPredioPuntoCompleto en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_vw_ubiprediopuntocompleto/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vw_UbiPredioPuntoCompleto"
    alt_label:
      - "ubi:Vw_UbiPredioPuntoCompleto"
      - "geodatosbolivia_lapaz_sit_alt_ubi_vw_ubiprediopuntocompleto"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_vw_ubiprediopuntocompleto/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 104043
      sha256: "a29c5ffafe9568afc05999287917a3847ec522ea3798fdc7ef93dd7f0f9b1b6f"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_vw_ubiprediopuntocompleto/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1167015
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_vw_ubiprediopuntocompleto/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 55065
      sha256: "d309fe13de1cc5f0b93d3e666ffc5a2a730a59f2dd7bdd4cb95231790e502d6a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_vw_ubiprediopuntocompleto/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_vw_ubiprediopuntocompleto/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_vw_ubiprediopuntocompleto/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170009, -16.579466, -67.669003, -15.766794]
---

# Vw_UbiPredioPuntoCompleto

Capa vectorial ubi:Vw_UbiPredioPuntoCompleto de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ubi:Vw_UbiPredioPuntoCompleto`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_ubi_vw_ubiprediopuntocompleto`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_vw_ubiprediopuntocompleto)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1893
- **Extensión WGS84:** `[-68.170009, -16.579466, -67.669003, -15.766794]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_vw_ubiprediopuntocompleto/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_ubi_vw_ubiprediopuntocompleto) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_vw_ubiprediopuntocompleto`).
[^metadata]: Metadatos de ubi:Vw_UbiPredioPuntoCompleto en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_vw_ubiprediopuntocompleto/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_vw_ubiprediopuntocompleto/datapackage.json`).
