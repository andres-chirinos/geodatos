---
type: "Dataset"
title: "layer_puentes_ge9t5"
description: "Capa vectorial infospie:layer_puentes_ge9t5 de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_puentes_ge9t5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_puentes_ge9t5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puentes_ge9t5/metadata.json"
    title: "Metadatos de infospie:layer_puentes_ge9t5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puentes_ge9t5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_puentes_ge9t5"
    alt_label:
      - "infospie:layer_puentes_ge9t5"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_puentes_ge9t5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_puentes_ge9t5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 67715
      sha256: "6e6817701bb764d3402c69c40834d4b5b83a76460e011c6349ba0043fa551e25"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_puentes_ge9t5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 263443
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_puentes_ge9t5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 37774
      sha256: "b8408b0221f3a5a97c28a60e5e7417d59a63ad4ecf1ea3cc89ca08f7412b5a78"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puentes_ge9t5/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puentes_ge9t5/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puentes_ge9t5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.321308, -22.717877, -58.431045, -10.962055]
---

# layer_puentes_ge9t5

Capa vectorial infospie:layer_puentes_ge9t5 de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_puentes_ge9t5`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_puentes_ge9t5`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_puentes_ge9t5)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 816
- **Extensión WGS84:** `[-69.321308, -22.717877, -58.431045, -10.962055]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puentes_ge9t5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_puentes_ge9t5) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_puentes_ge9t5`).
[^metadata]: Metadatos de infospie:layer_puentes_ge9t5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puentes_ge9t5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puentes_ge9t5/datapackage.json`).
