---
type: "Dataset"
title: "Evolución de la Mancha Urbana en la Región Metropolitana del Municipio de Montero - PTDI"
description: "El mapa describe la evolución de la mancha urbana del municipio de Montero, región metropolitana, durante los años 2001, 2012 y 2019, según el PTDI 2021 - 2025."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_evolucion_de_la_mancha_urbana_en_l_f4e8b36658df"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_evolucion_de_la_mancha_urbana_en_l_f4e8b36658df)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_evolucion_de_la_mancha_urbana_en_la_region_metrop_p7pvv/metadata.json"
    title: "Metadatos de infospie:layer_evolucion_de_la_mancha_urbana_en_la_region_metrop_p7pvv en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_evolucion_de_la_mancha_urbana_en_la_region_metrop_p7pvv/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Evolución de la Mancha Urbana en la Región Metropolitana del Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_evolucion_de_la_mancha_urbana_en_la_region_metrop_p7pvv"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_evolucion_de_la_mancha_urbana_en_l_f4e8b36658df"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_evolucion_de_la_mancha_urbana_en_l_f4e8b36658df/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 25833
      sha256: "1bbe896a100d2b29f40ce84a0d208ec3b3607bfa55ae3f080b9d0c8c21e9d0aa"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_evolucion_de_la_mancha_urbana_en_l_f4e8b36658df/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 74922
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_evolucion_de_la_mancha_urbana_en_l_f4e8b36658df/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40145
      sha256: "32ce4d50e2516ad738f2c13036cf11b6d630758be305c28ace657182b1ffbdee"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_evolucion_de_la_mancha_urbana_en_la_region_metrop_p7pvv/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_evolucion_de_la_mancha_urbana_en_la_region_metrop_p7pvv/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_evolucion_de_la_mancha_urbana_en_la_region_metrop_p7pvv/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.28769, -17.370941, -63.212127, -17.291223]
---

# Evolución de la Mancha Urbana en la Región Metropolitana del Municipio de Montero - PTDI

El mapa describe la evolución de la mancha urbana del municipio de Montero, región metropolitana, durante los años 2001, 2012 y 2019, según el PTDI 2021 - 2025.

## Ficha técnica

- **Capa original:** `infospie:layer_evolucion_de_la_mancha_urbana_en_la_region_metrop_p7pvv`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_evolucion_de_la_mancha_urbana_en_l_f4e8b36658df`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_evolucion_de_la_mancha_urbana_en_l_f4e8b36658df)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-63.28769, -17.370941, -63.212127, -17.291223]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_evolucion_de_la_mancha_urbana_en_la_region_metrop_p7pvv/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_evolucion_de_la_mancha_urbana_en_l_f4e8b36658df) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_evolucion_de_la_mancha_urbana_en_l_f4e8b36658df`).
[^metadata]: Metadatos de infospie:layer_evolucion_de_la_mancha_urbana_en_la_region_metrop_p7pvv en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_evolucion_de_la_mancha_urbana_en_la_region_metrop_p7pvv/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_evolucion_de_la_mancha_urbana_en_la_region_metrop_p7pvv/datapackage.json`).
