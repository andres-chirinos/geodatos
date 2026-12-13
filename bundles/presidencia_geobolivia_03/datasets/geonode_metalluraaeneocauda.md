---
type: "Dataset"
title: "metalluraaeneocauda"
description: "Capa vectorial geonode:metalluraaeneocauda de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metalluraaeneocauda"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metalluraaeneocauda)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metalluraaeneocauda/metadata.json"
    title: "Metadatos de geonode:metalluraaeneocauda en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metalluraaeneocauda/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "metalluraaeneocauda"
    alt_label:
      - "geonode:metalluraaeneocauda"
      - "geodatosbolivia_presidencia_geobolivia_geonode_metalluraaeneocauda"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metalluraaeneocauda/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 56629
      sha256: "d910979c2553c1728216248135d144ed90bcf25f6cd37e5f4d6f9139602919e1"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metalluraaeneocauda/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1269364
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metalluraaeneocauda/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 67732
      sha256: "f1124db2692bf80ae94164a3253d0c5f90e87a27a4b967c0457868ea1bf76944"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metalluraaeneocauda/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metalluraaeneocauda/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metalluraaeneocauda/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.691661, -17.866664, -64.433327, -12.324998]
---

# metalluraaeneocauda

Capa vectorial geonode:metalluraaeneocauda de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:metalluraaeneocauda`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_metalluraaeneocauda`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metalluraaeneocauda)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1408
- **Extensión WGS84:** `[-73.691661, -17.866664, -64.433327, -12.324998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metalluraaeneocauda/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metalluraaeneocauda) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metalluraaeneocauda`).
[^metadata]: Metadatos de geonode:metalluraaeneocauda en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metalluraaeneocauda/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metalluraaeneocauda/datapackage.json`).
