---
type: "Dataset"
title: "Refinerías a Nivel Nacional"
description: "El mapa muestra la ubicación de las refinerías de YPFB, permitiendo visualizar de manera más clara su distribución geográfica dentro del territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_refinerias_a_nivel_nacional_9422w"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_refinerias_a_nivel_nacional_9422w)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_refinerias_a_nivel_nacional_9422w/metadata.json"
    title: "Metadatos de infospie:layer_refinerias_a_nivel_nacional_9422w en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_refinerias_a_nivel_nacional_9422w/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Refinerías a Nivel Nacional"
    alt_label:
      - "infospie:layer_refinerias_a_nivel_nacional_9422w"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_refinerias_a_nivel_nacional_9422w"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_refinerias_a_nivel_nacional_9422w/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2702
      sha256: "c81cb1a8421c866af6e2ded872720ca53117be7de9660981142f97ae17a5d85f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_refinerias_a_nivel_nacional_9422w/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 862
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_refinerias_a_nivel_nacional_9422w/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17845
      sha256: "9648f5030153d1e9696acf3121f1423f1d2fe59d17ee10f2acbaa573e691fe3d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_refinerias_a_nivel_nacional_9422w/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_refinerias_a_nivel_nacional_9422w/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_refinerias_a_nivel_nacional_9422w/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.124396, -17.876939, -63.199173, -17.454082]
---

# Refinerías a Nivel Nacional

El mapa muestra la ubicación de las refinerías de YPFB, permitiendo visualizar de manera más clara su distribución geográfica dentro del territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_refinerias_a_nivel_nacional_9422w`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_refinerias_a_nivel_nacional_9422w`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_refinerias_a_nivel_nacional_9422w)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-66.124396, -17.876939, -63.199173, -17.454082]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_refinerias_a_nivel_nacional_9422w/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_refinerias_a_nivel_nacional_9422w) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_refinerias_a_nivel_nacional_9422w`).
[^metadata]: Metadatos de infospie:layer_refinerias_a_nivel_nacional_9422w en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_refinerias_a_nivel_nacional_9422w/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_refinerias_a_nivel_nacional_9422w/datapackage.json`).
