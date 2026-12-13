---
type: "Dataset"
title: "Mapa de Riesgos 2011"
description: "Mapa de Riesgos 2011 elaborado por la Dirección Especial de Gestión del Riesgo DEGIR."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_riesgos2011"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_riesgos2011)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_riesgos2011/metadata.json"
    title: "Metadatos de lapaz:riesgos2011 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_riesgos2011/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Riesgos 2011"
    alt_label:
      - "lapaz:riesgos2011"
      - "geodatosbolivia_lapaz_sit_lapaz_riesgos2011"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_riesgos2011/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 676942
      sha256: "f7aab4f9f61e90df622e668abde83b3b95386e4e4576d0b53ff81c0b74a94b24"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_riesgos2011/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2904213
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_riesgos2011/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 549289
      sha256: "b149468e9951b504896b9a02b584bfb21c92823376757f87879a5b1d62b56b2a"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_riesgos2011/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_riesgos2011/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_riesgos2011/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171015, -16.601219, -68.025271, -16.43708]
---

# Mapa de Riesgos 2011

Mapa de Riesgos 2011 elaborado por la Dirección Especial de Gestión del Riesgo DEGIR.

## Ficha técnica

- **Capa original:** `lapaz:riesgos2011`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lapaz_riesgos2011`](https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_riesgos2011)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.171015, -16.601219, -68.025271, -16.43708]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_riesgos2011/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_riesgos2011) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_riesgos2011`).
[^metadata]: Metadatos de lapaz:riesgos2011 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_riesgos2011/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_riesgos2011/datapackage.json`).
