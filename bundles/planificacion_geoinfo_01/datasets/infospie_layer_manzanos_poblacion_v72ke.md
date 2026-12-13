---
type: "Dataset"
title: "layer_manzanos_poblacion_v72ke"
description: "Capa vectorial infospie:layer_manzanos_poblacion_v72ke de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_manzanos_poblacion_v72ke"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_manzanos_poblacion_v72ke)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_manzanos_poblacion_v72ke/metadata.json"
    title: "Metadatos de infospie:layer_manzanos_poblacion_v72ke en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_manzanos_poblacion_v72ke/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_manzanos_poblacion_v72ke"
    alt_label:
      - "infospie:layer_manzanos_poblacion_v72ke"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_manzanos_poblacion_v72ke"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_manzanos_poblacion_v72ke/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 61866055
      sha256: "29fc083ca0a4c9b74b78f085071b8e8978b3b5b6131a75cfbc6751fa31b9fab4"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_manzanos_poblacion_v72ke/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 222094477
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_manzanos_poblacion_v72ke/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 11995469
      sha256: "624d5c7b997942156ee4a138899de197e63b3e4b9a55910d2e1b7cad8864fb40"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_manzanos_poblacion_v72ke/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_manzanos_poblacion_v72ke/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_manzanos_poblacion_v72ke/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.488982, -22.853756, -57.700112, -10.05575]
---

# layer_manzanos_poblacion_v72ke

Capa vectorial infospie:layer_manzanos_poblacion_v72ke de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_manzanos_poblacion_v72ke`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_manzanos_poblacion_v72ke`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_manzanos_poblacion_v72ke)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 187357
- **Extensión WGS84:** `[-69.488982, -22.853756, -57.700112, -10.05575]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_manzanos_poblacion_v72ke/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_manzanos_poblacion_v72ke) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_manzanos_poblacion_v72ke`).
[^metadata]: Metadatos de infospie:layer_manzanos_poblacion_v72ke en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_manzanos_poblacion_v72ke/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_manzanos_poblacion_v72ke/datapackage.json`).
