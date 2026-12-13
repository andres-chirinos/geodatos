---
type: "Dataset"
title: "Localización de Silos EMAPA_ 2017"
description: "El mapa muestra los silos de la Empresa de Apoyo a la Producción de Alimentos (EMAPA) en el territorio nacional. Los silos es una construcción diseñada para almacenar grano y otros materiales a granel; son parte del ciclo de acopio de la agricultura. Dato actualizado a marzo 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_silos_emapa2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_silos_emapa2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_silos_emapa2017/metadata.json"
    title: "Metadatos de geonode:silos_emapa2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_silos_emapa2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Silos EMAPA_ 2017"
    alt_label:
      - "geonode:silos_emapa2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_silos_emapa2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_silos_emapa2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3416
      sha256: "16b8b78a3401146c3ebc829d430226cd0965e8a6fa8b85742072e1a31d5b66de"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_silos_emapa2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2839
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_silos_emapa2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19590
      sha256: "66006376760a953bc5f3593701c3f222e0764bffb64abf5dd74651158eac3808"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_silos_emapa2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_silos_emapa2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_silos_emapa2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.457581, -21.265747, -62.561504, -16.849116]
---

# Localización de Silos EMAPA_ 2017

El mapa muestra los silos de la Empresa de Apoyo a la Producción de Alimentos (EMAPA) en el territorio nacional. Los silos es una construcción diseñada para almacenar grano y otros materiales a granel; son parte del ciclo de acopio de la agricultura. Dato actualizado a marzo 2017.

## Ficha técnica

- **Capa original:** `geonode:silos_emapa2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_silos_emapa2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_silos_emapa2017)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-63.457581, -21.265747, -62.561504, -16.849116]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_silos_emapa2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_silos_emapa2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_silos_emapa2017`).
[^metadata]: Metadatos de geonode:silos_emapa2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_silos_emapa2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_silos_emapa2017/datapackage.json`).
