---
type: "Dataset"
title: "Tramites Catastro Masivo - SITv3"
description: "Capa vectorial catastro:SITv3CatastroTramite de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_sitv3catastrotramite"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_sitv3catastrotramite)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_sitv3catastrotramite/metadata.json"
    title: "Metadatos de catastro:SITv3CatastroTramite en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_sitv3catastrotramite/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tramites Catastro Masivo - SITv3"
    alt_label:
      - "catastro:SITv3CatastroTramite"
      - "geodatosbolivia_lapaz_sit_alt_catastro_sitv3catastrotramite"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_sitv3catastrotramite/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 212949371
      sha256: "dd80c67b9db8d0aca70b3de34d901dbddeb99c1d3aa02f68bdfb535935765bda"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_sitv3catastrotramite/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 331630747
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_sitv3catastrotramite/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 133364
      sha256: "12e788d48f09da452b99cab49c1c256c8552aaac1e849b524e2b51c85ca855f1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_sitv3catastrotramite/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_sitv3catastrotramite/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_sitv3catastrotramite/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17086, -16.589814, -68.032504, -16.396856]
---

# Tramites Catastro Masivo - SITv3

Capa vectorial catastro:SITv3CatastroTramite de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `catastro:SITv3CatastroTramite`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_sitv3catastrotramite`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_sitv3catastrotramite)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 6086
- **Extensión WGS84:** `[-68.17086, -16.589814, -68.032504, -16.396856]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_sitv3catastrotramite/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_sitv3catastrotramite) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_sitv3catastrotramite`).
[^metadata]: Metadatos de catastro:SITv3CatastroTramite en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_sitv3catastrotramite/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_sitv3catastrotramite/datapackage.json`).
