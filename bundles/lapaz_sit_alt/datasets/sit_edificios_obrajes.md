---
type: "Dataset"
title: "EdificiosObrajes"
description: "Capa vectorial sit:Edificios_Obrajes de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_edificios_obrajes"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_edificios_obrajes)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_edificios_obrajes/metadata.json"
    title: "Metadatos de sit:Edificios_Obrajes en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_edificios_obrajes/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "EdificiosObrajes"
    alt_label:
      - "sit:Edificios_Obrajes"
      - "geodatosbolivia_lapaz_sit_alt_sit_edificios_obrajes"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_edificios_obrajes/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10808
      sha256: "12a7e5427f07e3a8d19b8c50652c4ee7008a7cd98e4ada53484a4f8997fa1255"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_edificios_obrajes/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 43441
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_edificios_obrajes/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24186
      sha256: "4835235009bf71e1caeae8ff747509b0f79860be6129085e5030187e38f5246e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_edificios_obrajes/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_edificios_obrajes/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_edificios_obrajes/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.114926, -16.53008, -68.099972, -16.519641]
---

# EdificiosObrajes

Capa vectorial sit:Edificios_Obrajes de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:Edificios_Obrajes`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_edificios_obrajes`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_edificios_obrajes)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 115
- **Extensión WGS84:** `[-68.114926, -16.53008, -68.099972, -16.519641]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_edificios_obrajes/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_edificios_obrajes) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_edificios_obrajes`).
[^metadata]: Metadatos de sit:Edificios_Obrajes en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_edificios_obrajes/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_edificios_obrajes/datapackage.json`).
