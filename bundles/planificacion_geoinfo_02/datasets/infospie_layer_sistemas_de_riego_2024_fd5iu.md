---
type: "Dataset"
title: "Sistemas de riego (2024)"
description: "El mapa presenta información sobre el estado en que se encuentra los proyectos de riego en Bolivia para el año 2024."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2024_fd5iu"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2024_fd5iu)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_de_riego_2024_fd5iu/metadata.json"
    title: "Metadatos de infospie:layer_sistemas_de_riego_2024_fd5iu en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_de_riego_2024_fd5iu/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sistemas de riego (2024)"
    alt_label:
      - "infospie:layer_sistemas_de_riego_2024_fd5iu"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2024_fd5iu"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2024_fd5iu/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 149136
      sha256: "692b2745cf19713513d24b0e876f64f17f3baac2718958aa75f36b1e4ed03160"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2024_fd5iu/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1133515
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2024_fd5iu/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 79472
      sha256: "8af29b17a4a9bb7505b3a00d6ab6a7ce98e031178e09fc5412f6aee166e83320"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_de_riego_2024_fd5iu/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_de_riego_2024_fd5iu/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_de_riego_2024_fd5iu/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.530126, -22.717941, -59.714741, -14.819743]
---

# Sistemas de riego (2024)

El mapa presenta información sobre el estado en que se encuentra los proyectos de riego en Bolivia para el año 2024.

## Ficha técnica

- **Capa original:** `infospie:layer_sistemas_de_riego_2024_fd5iu`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2024_fd5iu`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2024_fd5iu)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1902
- **Extensión WGS84:** `[-69.530126, -22.717941, -59.714741, -14.819743]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_de_riego_2024_fd5iu/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2024_fd5iu) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2024_fd5iu`).
[^metadata]: Metadatos de infospie:layer_sistemas_de_riego_2024_fd5iu en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_de_riego_2024_fd5iu/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_de_riego_2024_fd5iu/datapackage.json`).
