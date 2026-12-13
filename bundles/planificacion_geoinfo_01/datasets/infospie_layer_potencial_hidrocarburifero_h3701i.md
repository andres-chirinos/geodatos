---
type: "Dataset"
title: "Potencial hidrocarburífero"
description: "El mapa presenta el potencial hidrocarburífero clasificado por su desempeño en el territorio nacional."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_hidrocarburifero_h3701i"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_hidrocarburifero_h3701i)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_potencial_hidrocarburifero_h3701i/metadata.json"
    title: "Metadatos de infospie:layer_potencial_hidrocarburifero_h3701i en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_potencial_hidrocarburifero_h3701i/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Potencial hidrocarburífero"
    alt_label:
      - "infospie:layer_potencial_hidrocarburifero_h3701i"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_hidrocarburifero_h3701i"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_hidrocarburifero_h3701i/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7199459
      sha256: "6c6d659308f73fe6b9f475920c49e9867254c95698213178ae9163e875ea3cd6"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_hidrocarburifero_h3701i/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24552278
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_hidrocarburifero_h3701i/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1865353
      sha256: "5defc4e87c33688b1c1a2eec3885cf12ca16dc07efe80e565f7e6b8c2ad46032"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_potencial_hidrocarburifero_h3701i/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_potencial_hidrocarburifero_h3701i/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_potencial_hidrocarburifero_h3701i/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454702, -9.669735]
---

# Potencial hidrocarburífero

El mapa presenta el potencial hidrocarburífero clasificado por su desempeño en el territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_potencial_hidrocarburifero_h3701i`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_hidrocarburifero_h3701i`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_hidrocarburifero_h3701i)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 537
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454702, -9.669735]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_potencial_hidrocarburifero_h3701i/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_hidrocarburifero_h3701i) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_potencial_hidrocarburifero_h3701i`).
[^metadata]: Metadatos de infospie:layer_potencial_hidrocarburifero_h3701i en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_potencial_hidrocarburifero_h3701i/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_potencial_hidrocarburifero_h3701i/datapackage.json`).
