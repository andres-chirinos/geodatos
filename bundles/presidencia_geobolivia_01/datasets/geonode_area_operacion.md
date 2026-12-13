---
type: "Dataset"
title: "Áreas de operación del sistema eléctrico en Bolivia_ 2012"
description: "Información gráfica de las zonas de concesión y zonas para el ejercicio de la actividad de distribución de energía eléctrica otorgada a empresas y cooperativas cuya demanda de energía es mayor a 2000 kilovatios (kv) en Bolivia. Elaborado por la Autoridad de fiscalización y control de electricidad (…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_area_operacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_area_operacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_operacion/metadata.json"
    title: "Metadatos de geonode:area_operacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_operacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas de operación del sistema eléctrico en Bolivia_ 2012"
    alt_label:
      - "geonode:area_operacion"
      - "geodatosbolivia_presidencia_geobolivia_geonode_area_operacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_area_operacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12168632
      sha256: "fb5743d77c1784540d4e28091a83baca34663950b6767b9b5b428f2e4b84bfbe"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_area_operacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23906938
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_area_operacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1401943
      sha256: "bd5664c22eabc6ad67f0a4a2985ea0f2765c68a6bc793bcd6630676acd77ba5b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_operacion/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_operacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_operacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.537162, -22.870911, -57.699581, -10.730177]
---

# Áreas de operación del sistema eléctrico en Bolivia_ 2012

Información gráfica de las zonas de concesión y zonas para el ejercicio de la actividad de distribución de energía eléctrica otorgada a empresas y cooperativas cuya demanda de energía es mayor a 2000 kilovatios (kv) en Bolivia. Elaborado por la Autoridad de fiscalización y control de electricidad (AE) con datos actualizados a diciembre del año 2012 a escala 1:4500000.

## Ficha técnica

- **Capa original:** `geonode:area_operacion`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_area_operacion`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_area_operacion)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 203
- **Extensión WGS84:** `[-69.537162, -22.870911, -57.699581, -10.730177]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_operacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_area_operacion) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_area_operacion`).
[^metadata]: Metadatos de geonode:area_operacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_operacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_operacion/datapackage.json`).
