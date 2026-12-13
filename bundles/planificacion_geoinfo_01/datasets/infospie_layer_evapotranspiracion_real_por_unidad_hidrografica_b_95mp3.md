---
type: "Dataset"
title: "Evapotranspiración Real por Unidad Hidrográfica (Balance Hídrico 1980-2020)"
description: "El mapa muestra la evapotranspiración real (ETR) media multianual para el periodo hidrológico 1980-2020. Se puede observar que la distribución de la evapotranspiración actual es proporcional con la disponibilidad de precipitación y por ende con la humedad en el suelo en relación con su proceso de s…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_evapotranspiracion_real_por_unidad_9e52223218de"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_evapotranspiracion_real_por_unidad_9e52223218de)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_evapotranspiracion_real_por_unidad_hidrografica_b_95mp3/metadata.json"
    title: "Metadatos de infospie:layer_evapotranspiracion_real_por_unidad_hidrografica_b_95mp3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_evapotranspiracion_real_por_unidad_hidrografica_b_95mp3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Evapotranspiración Real por Unidad Hidrográfica (Balance Hídrico 1980-2020)"
    alt_label:
      - "infospie:layer_evapotranspiracion_real_por_unidad_hidrografica_b_95mp3"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_evapotranspiracion_real_por_unidad_9e52223218de"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_evapotranspiracion_real_por_unidad_9e52223218de/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18530910
      sha256: "2bbc110deb15571fb6902a1c6d844b47fd3715c6b756754585c8bd92796dc9aa"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_evapotranspiracion_real_por_unidad_9e52223218de/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 58437594
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_evapotranspiracion_real_por_unidad_9e52223218de/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2202251
      sha256: "3c4c720addfacf4b641ccf638f43166abe9c12748546fe2674814dac484e20aa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_evapotranspiracion_real_por_unidad_hidrografica_b_95mp3/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_evapotranspiracion_real_por_unidad_hidrografica_b_95mp3/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_evapotranspiracion_real_por_unidad_hidrografica_b_95mp3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.906219, -57.454433, -9.669631]
---

# Evapotranspiración Real por Unidad Hidrográfica (Balance Hídrico 1980-2020)

El mapa muestra la evapotranspiración real (ETR) media multianual para el periodo hidrológico 1980-2020. Se puede observar que la distribución de la evapotranspiración actual es proporcional con la disponibilidad de precipitación y por ende con la humedad en el suelo en relación con su proceso de saturación. En este sentido, los valores máximos medios de las ETR se situación en la al norte de la Macrocuenca Amazónica entre el Pando y Cochabamba con valores por encima de los 1000 mm año y con un máximo cercano a 1400 mm año. En contraste, los valores mínimos de ETR media se ubican al suroeste del país entre el altiplano y la Cordillera Occidental sobre la Macrocuenca Endorreica con valores inferiores a 150 mm año.

## Ficha técnica

- **Capa original:** `infospie:layer_evapotranspiracion_real_por_unidad_hidrografica_b_95mp3`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_evapotranspiracion_real_por_unidad_9e52223218de`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_evapotranspiracion_real_por_unidad_9e52223218de)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 65
- **Extensión WGS84:** `[-69.644412, -22.906219, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_evapotranspiracion_real_por_unidad_hidrografica_b_95mp3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_evapotranspiracion_real_por_unidad_9e52223218de) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_evapotranspiracion_real_por_unidad_9e52223218de`).
[^metadata]: Metadatos de infospie:layer_evapotranspiracion_real_por_unidad_hidrografica_b_95mp3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_evapotranspiracion_real_por_unidad_hidrografica_b_95mp3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_evapotranspiracion_real_por_unidad_hidrografica_b_95mp3/datapackage.json`).
