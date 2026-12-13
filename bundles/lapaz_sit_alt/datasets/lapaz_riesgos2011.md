---
type: "Dataset"
title: "Mapa de Riesgos 2011"
description: "Mapa de Riesgos 2011 elaborado por la Dirección Especial de Gestión del Riesgo DEGIR."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_riesgos2011"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_riesgos2011)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgos2011/metadata.json"
    title: "Metadatos de lapaz:riesgos2011 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgos2011/datapackage.json"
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
      - "geodatosbolivia_lapaz_sit_alt_lapaz_riesgos2011"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_riesgos2011/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 707355
      sha256: "cce5dc14e162069246acfd9cc60048e537dc9db3ef2a8d09da686465b777302d"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_riesgos2011/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3065022
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_riesgos2011/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 577437
      sha256: "0e9c94a9d250f7c12c8efed8f445f92aa3b50b0d67a4aeda7974b1dfc06c2636"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgos2011/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgos2011/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgos2011/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171015, -16.602041, -68.025271, -16.436584]
---

# Mapa de Riesgos 2011

Mapa de Riesgos 2011 elaborado por la Dirección Especial de Gestión del Riesgo DEGIR.

## Ficha técnica

- **Capa original:** `lapaz:riesgos2011`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_riesgos2011`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_riesgos2011)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5321
- **Extensión WGS84:** `[-68.171015, -16.602041, -68.025271, -16.436584]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgos2011/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_riesgos2011) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_riesgos2011`).
[^metadata]: Metadatos de lapaz:riesgos2011 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgos2011/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgos2011/datapackage.json`).
