---
type: "Dataset"
title: "Clima actual en la Cuenca Coroico"
description: "El mapa muestra el Clima actual en la Cuenca Coroico. Esta imagen analiza la precipitación anual en la cuenca del río Coroico, Bolivia, y compara datos actuales (1981-2010) con proyecciones futuras bajo el escenario climático SSP5 85 (2041-2070), además de mostrar la diferencia de precipitación pro…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_clima_actual_en_la_cuenca_coroico_fl9m"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_clima_actual_en_la_cuenca_coroico_fl9m)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_clima_actual_en_la_cuenca_coroico_fl9m/metadata.json"
    title: "Metadatos de infospie:layer_clima_actual_en_la_cuenca_coroico_fl9m en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_clima_actual_en_la_cuenca_coroico_fl9m/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Clima actual en la Cuenca Coroico"
    alt_label:
      - "infospie:layer_clima_actual_en_la_cuenca_coroico_fl9m"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_clima_actual_en_la_cuenca_coroico_fl9m"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_clima_actual_en_la_cuenca_coroico_fl9m/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 347923
      sha256: "419e54b51f2a3af33e99eaed4b09a8954f25ef317c234ae1d9525fd2d8750b25"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_clima_actual_en_la_cuenca_coroico_fl9m/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1295476
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_clima_actual_en_la_cuenca_coroico_fl9m/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 282084
      sha256: "eac7a80b2e58e57ae6ed8814c9371536846fd97324221e3c6cb2accdee51717f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_clima_actual_en_la_cuenca_coroico_fl9m/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_clima_actual_en_la_cuenca_coroico_fl9m/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_clima_actual_en_la_cuenca_coroico_fl9m/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.538211, -16.420716, -67.226498, -15.097975]
---

# Clima actual en la Cuenca Coroico

El mapa muestra el Clima actual en la Cuenca Coroico. Esta imagen analiza la precipitación anual en la cuenca del río Coroico, Bolivia, y compara 
datos actuales (1981-2010) con proyecciones futuras bajo el escenario climático SSP5 85 (2041-2070), además de mostrar la diferencia de precipitación proyectada entre ambos períodos.
Precipitación Actual (1981-2010): Los valores de precipitación anual en la cuenca varían considerablemente, con un rango que va desde 842.3 mm en Teoponte hasta 1,643.7 mm en áreas más húmedas cercanas a La Paz. Las áreas con mayor precipitación se ubican en las zonas occidentales y centrales de la cuenca, mientras que las áreas más secas se encuentran en zonas elevadas al norte.
Precipitación Futura (2041-2070): Bajo el escenario SSP5-85, se proyecta una disminución general de la precipitación en toda la cuenca, con valores que van desde 630.3 mm en las áreas más secas (Teoponte) hasta 1,474.9 mm en las zonas con mayor precipitación cerca de La Paz. Esto muestra una disminución en los niveles de precipitación en casi todas las áreas, particularmente en las zonas que previamente 
recibían mayor cantidad de agua.
Diferencia de Precipitación (Futuro - Actual): El mapa de diferencias muestra una reducción significativa de la precipitación en toda la cuenca, con disminuciones que varían entre 56.9 mm y 121.6 mm. Las reducciones más acentuadas se observan en el centro y el norte de la cuenca, especialmente en áreas como Teoponte, Tipuani y La Paz

## Ficha técnica

- **Capa original:** `infospie:layer_clima_actual_en_la_cuenca_coroico_fl9m`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_clima_actual_en_la_cuenca_coroico_fl9m`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_clima_actual_en_la_cuenca_coroico_fl9m)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 714
- **Extensión WGS84:** `[-68.538211, -16.420716, -67.226498, -15.097975]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_clima_actual_en_la_cuenca_coroico_fl9m/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_clima_actual_en_la_cuenca_coroico_fl9m) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_clima_actual_en_la_cuenca_coroico_fl9m`).
[^metadata]: Metadatos de infospie:layer_clima_actual_en_la_cuenca_coroico_fl9m en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_clima_actual_en_la_cuenca_coroico_fl9m/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_clima_actual_en_la_cuenca_coroico_fl9m/datapackage.json`).
