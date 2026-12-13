---
type: "Dataset"
title: "Mapa de aerodromos civiles de Bolivia_ 2013"
description: "Este mapa presenta la distribución de aeródromos civiles (pistas y helipuertos) de uso privado que se encuentran en territorio Boliviano y son administrados por la Dirección General de Aeronautica Civil (DGAC), tomando en cuenta que son instalaciones que en su mayoría constan solo de pista de aterr…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aerodromos_privados_2012"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aerodromos_privados_2012)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aerodromos_privados_2012/metadata.json"
    title: "Metadatos de geonode:aerodromos_privados_2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aerodromos_privados_2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de aerodromos civiles de Bolivia_ 2013"
    alt_label:
      - "geonode:aerodromos_privados_2012"
      - "geodatosbolivia_presidencia_geobolivia_geonode_aerodromos_privados_2012"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aerodromos_privados_2012/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9044
      sha256: "969871ab36fcd319fbb411fad246f8a087eb11ab0e33e198051e20fa2261afc9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aerodromos_privados_2012/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26639
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aerodromos_privados_2012/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23321
      sha256: "73c2817b28cb828a0dd9074d036a1bccd181710ac6df2f0e7aada6f42e719052"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aerodromos_privados_2012/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aerodromos_privados_2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aerodromos_privados_2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.684722, -21.338333, -57.823056, -10.035]
---

# Mapa de aerodromos civiles de Bolivia_ 2013

Este mapa presenta la distribución de aeródromos civiles (pistas y helipuertos) de uso privado que se encuentran en territorio Boliviano y son administrados por la Dirección General de Aeronautica Civil (DGAC), tomando en cuenta que son instalaciones que en su mayoría constan solo de pista de aterrizaje y estan destinados total o parcialmente a la llegada, partida o movimiento de aeronaves de uso privado. Elaborado por la Dirección General de Aeronautica Civil (DGAC) institución destinada a planificar, normar y fiscalizar las actividades técnicas y operativas, de la aeronáutica civil boliviana, con datos actualizados a mayo de 2013.

## Ficha técnica

- **Capa original:** `geonode:aerodromos_privados_2012`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_aerodromos_privados_2012`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aerodromos_privados_2012)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 55
- **Extensión WGS84:** `[-67.684722, -21.338333, -57.823056, -10.035]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aerodromos_privados_2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aerodromos_privados_2012) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aerodromos_privados_2012`).
[^metadata]: Metadatos de geonode:aerodromos_privados_2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aerodromos_privados_2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aerodromos_privados_2012/datapackage.json`).
