---
type: "Dataset"
title: "Cuencas con instrumentos de planificación."
description: "El mapa presenta las cuencas con instrumentos de planificación que orientan apoyan al acceso y uso equitativo del agua en cantidad y calidad (también denominados PDC)."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_con_instrumentos_de_planificacion_z6n1f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_con_instrumentos_de_planificacion_z6n1f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuencas_con_instrumentos_de_planificacion_z6n1f/metadata.json"
    title: "Metadatos de infospie:layer_cuencas_con_instrumentos_de_planificacion_z6n1f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuencas_con_instrumentos_de_planificacion_z6n1f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuencas con instrumentos de planificación."
    alt_label:
      - "infospie:layer_cuencas_con_instrumentos_de_planificacion_z6n1f"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_con_instrumentos_de_planificacion_z6n1f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_con_instrumentos_de_planificacion_z6n1f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4324135
      sha256: "b8ad460b6da0e28e89f11a6d78527c40c4482a51825851ed2c4a9f8befd03130"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_con_instrumentos_de_planificacion_z6n1f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16538179
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_con_instrumentos_de_planificacion_z6n1f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 686501
      sha256: "f23109582bbedca372768048d9eb08014125941639cb479d782c2a110a55cd29"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuencas_con_instrumentos_de_planificacion_z6n1f/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuencas_con_instrumentos_de_planificacion_z6n1f/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuencas_con_instrumentos_de_planificacion_z6n1f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.365902, -22.880079, -60.244989, -11.002145]
---

# Cuencas con instrumentos de planificación.

El mapa presenta las cuencas con instrumentos de planificación que orientan  apoyan al acceso y uso equitativo del agua en cantidad y calidad (también denominados PDC).

## Ficha técnica

- **Capa original:** `infospie:layer_cuencas_con_instrumentos_de_planificacion_z6n1f`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_con_instrumentos_de_planificacion_z6n1f`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_con_instrumentos_de_planificacion_z6n1f)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 378
- **Extensión WGS84:** `[-69.365902, -22.880079, -60.244989, -11.002145]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuencas_con_instrumentos_de_planificacion_z6n1f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_con_instrumentos_de_planificacion_z6n1f) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cuencas_con_instrumentos_de_planificacion_z6n1f`).
[^metadata]: Metadatos de infospie:layer_cuencas_con_instrumentos_de_planificacion_z6n1f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuencas_con_instrumentos_de_planificacion_z6n1f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuencas_con_instrumentos_de_planificacion_z6n1f/datapackage.json`).
