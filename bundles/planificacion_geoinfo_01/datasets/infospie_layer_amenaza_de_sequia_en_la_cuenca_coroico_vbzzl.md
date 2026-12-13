---
type: "Dataset"
title: "Amenaza de sequía en la Cuenca Coroico"
description: "El mapa muestra la Amenaza de sequía en la Cuenca Coroico. Bolivia por ser un país Andino, enfrenta episodios recurrentes de poca o excesiva precipitación debido a factores fisiográficos. La presencia de Cordillera de los Andes se constituye en una barrera física para el ingreso de las masas de air…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_sequia_en_la_cuenca_coroico_vbzzl"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_sequia_en_la_cuenca_coroico_vbzzl)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_sequia_en_la_cuenca_coroico_vbzzl/metadata.json"
    title: "Metadatos de infospie:layer_amenaza_de_sequia_en_la_cuenca_coroico_vbzzl en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_sequia_en_la_cuenca_coroico_vbzzl/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amenaza de sequía en la Cuenca Coroico"
    alt_label:
      - "infospie:layer_amenaza_de_sequia_en_la_cuenca_coroico_vbzzl"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_sequia_en_la_cuenca_coroico_vbzzl"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_sequia_en_la_cuenca_coroico_vbzzl/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 641616
      sha256: "f12814ec92cf9b12554bbc0a4953677eed90b01ed2b04ad62ef4104d9d0fd078"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_sequia_en_la_cuenca_coroico_vbzzl/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1915446
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_sequia_en_la_cuenca_coroico_vbzzl/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 134990
      sha256: "7ee2641ec5fabe68e353a7dbad4357850c65788205accc01d191370ca5f58645"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_sequia_en_la_cuenca_coroico_vbzzl/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_sequia_en_la_cuenca_coroico_vbzzl/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_sequia_en_la_cuenca_coroico_vbzzl/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.538204, -16.420691, -67.226629, -15.099526]
---

# Amenaza de sequía en la Cuenca Coroico

El mapa muestra la Amenaza de sequía en la Cuenca Coroico. Bolivia por ser un país Andino, enfrenta episodios recurrentes de poca o excesiva precipitación debido a factores fisiográficos. La presencia de Cordillera de los Andes se constituye en una barrera física para el ingreso de las masas de aire húmedo, que es muy importante para la ocurrencia y distribución de la precipitación.
De esta manera, los diferentes sectores geográficos en Bolivia, se encuentran frecuentemente sujetos a múltiples fenómenos climáticos de los cuales, la sequía es parte en casi todo el territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_amenaza_de_sequia_en_la_cuenca_coroico_vbzzl`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_sequia_en_la_cuenca_coroico_vbzzl`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_sequia_en_la_cuenca_coroico_vbzzl)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 141
- **Extensión WGS84:** `[-68.538204, -16.420691, -67.226629, -15.099526]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_sequia_en_la_cuenca_coroico_vbzzl/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_sequia_en_la_cuenca_coroico_vbzzl) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_sequia_en_la_cuenca_coroico_vbzzl`).
[^metadata]: Metadatos de infospie:layer_amenaza_de_sequia_en_la_cuenca_coroico_vbzzl en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_sequia_en_la_cuenca_coroico_vbzzl/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_sequia_en_la_cuenca_coroico_vbzzl/datapackage.json`).
