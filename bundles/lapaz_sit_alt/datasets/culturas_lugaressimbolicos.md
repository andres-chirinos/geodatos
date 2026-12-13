---
type: "Dataset"
title: "Lugares Simbolicos"
description: "Mapa Cultural, Lugares simbolicos, sagrados, miradores, SMC"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_lugaressimbolicos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_culturas_lugaressimbolicos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_lugaressimbolicos/metadata.json"
    title: "Metadatos de culturas:lugaresSimbolicos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_lugaressimbolicos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Lugares Simbolicos"
    alt_label:
      - "culturas:lugaresSimbolicos"
      - "geodatosbolivia_lapaz_sit_alt_culturas_lugaressimbolicos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_lugaressimbolicos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13939
      sha256: "ca33fc557018bcb3c79ca32a04ba56831bf67239d40e3f0462dfb3368f599ee7"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_lugaressimbolicos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 32488
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_lugaressimbolicos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21011
      sha256: "20beafe16b31b4dc6225c117893a2afb2893751b2721307d95fa9d57641d10bf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_lugaressimbolicos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_lugaressimbolicos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_lugaressimbolicos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.16867, -16.561693, -67.994844, -16.182905]
---

# Lugares Simbolicos

Mapa Cultural, Lugares simbolicos, sagrados, miradores, SMC

## Ficha técnica

- **Capa original:** `culturas:lugaresSimbolicos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_culturas_lugaressimbolicos`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_lugaressimbolicos)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 31
- **Extensión WGS84:** `[-68.16867, -16.561693, -67.994844, -16.182905]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_lugaressimbolicos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_culturas_lugaressimbolicos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_lugaressimbolicos`).
[^metadata]: Metadatos de culturas:lugaresSimbolicos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_lugaressimbolicos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_lugaressimbolicos/datapackage.json`).
