---
type: "Dataset"
title: "Geomorfológico"
description: "El mapa presenta las formas de relieve y las características del paisaje en el territorio nacional identifica y clasifica diferentes unidades geomorfológicas, como montañas, valles, mesetas, llanuras, entre otros elementos del relieve, así como también las características geológicas y geomorfológic…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_geomorfologico_m5vfw"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_geomorfologico_m5vfw)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_geomorfologico_m5vfw/metadata.json"
    title: "Metadatos de infospie:layer_geomorfologico_m5vfw en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_geomorfologico_m5vfw/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Geomorfológico"
    alt_label:
      - "infospie:layer_geomorfologico_m5vfw"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_geomorfologico_m5vfw"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_geomorfologico_m5vfw/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18418607
      sha256: "26f99af7accead434e8ba7780d55012918feef802638031a936073ee591d2ab0"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_geomorfologico_m5vfw/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 66885455
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_geomorfologico_m5vfw/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5070423
      sha256: "a9c64fffd6755a2de9dad062cd80442cfecf2c9e7c10dd02b3b1fae33ade2805"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_geomorfologico_m5vfw/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_geomorfologico_m5vfw/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_geomorfologico_m5vfw/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454643, -9.669664]
---

# Geomorfológico

El mapa presenta las formas de relieve y las características del paisaje en el territorio nacional  identifica y clasifica diferentes unidades geomorfológicas, como montañas, valles, mesetas, llanuras, entre otros elementos del relieve, así como también las características geológicas y geomorfológicas asociadas a cada unidad.

## Ficha técnica

- **Capa original:** `infospie:layer_geomorfologico_m5vfw`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_geomorfologico_m5vfw`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_geomorfologico_m5vfw)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5498
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454643, -9.669664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_geomorfologico_m5vfw/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_geomorfologico_m5vfw) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_geomorfologico_m5vfw`).
[^metadata]: Metadatos de infospie:layer_geomorfologico_m5vfw en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_geomorfologico_m5vfw/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_geomorfologico_m5vfw/datapackage.json`).
