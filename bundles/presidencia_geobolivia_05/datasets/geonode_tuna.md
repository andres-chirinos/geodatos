---
type: "Dataset"
title: "Producción de Tuna en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican entre las zonas de los Yungas del Norte, los Valles Cerrados y el Altiplano del Departamento. La zona de mayor producción potencial se ubica en la zona de los Valles Cerrados, al sur-este principalmente. Se extiende al nor-oeste de los Valles Cerrad…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tuna"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tuna)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tuna/metadata.json"
    title: "Metadatos de geonode:tuna en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tuna/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Tuna en el Departamento de La Paz"
    alt_label:
      - "geonode:tuna"
      - "geodatosbolivia_presidencia_geobolivia_geonode_tuna"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tuna/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 340318
      sha256: "36f8e178cb7605dcc4aa7e49fac13a49a575f7dc11d5570593850bcf7e3bf3af"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tuna/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 726705
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tuna/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 87893
      sha256: "34179879c682e860d6c993832afee53bcd24da06ff7a29f059d5621326376ca8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tuna/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tuna/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tuna/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.192143, -17.591752, -67.073767, -13.949214]
---

# Producción de Tuna en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican entre las zonas de los Yungas del Norte, los Valles Cerrados y el Altiplano del Departamento. La zona de mayor producción potencial se ubica en la zona de los Valles Cerrados, al sur-este principalmente. Se extiende al nor-oeste de los Valles Cerrados, oeste y sur de los Yungas del Norte, como también el este del Altiplano Central. Los municipios de Sapahaqui, Mecapaca y Luribay, son los tres municipios más representativos por su producción que alcanza el 95% de la producción total. Es significativamente importante la producción del municipio de Sapahaqui que de manera individual produce el 70% de tuna en el departamento.

## Ficha técnica

- **Capa original:** `geonode:tuna`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_tuna`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tuna)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 22
- **Extensión WGS84:** `[-69.192143, -17.591752, -67.073767, -13.949214]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tuna/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tuna) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tuna`).
[^metadata]: Metadatos de geonode:tuna en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tuna/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tuna/datapackage.json`).
