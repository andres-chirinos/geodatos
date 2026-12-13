---
type: "Dataset"
title: "Riesgo de incendios forestales en la Cuenca Coroico"
description: "El mapa muestra el riesgo de incendios forestales en la Cuenca Coroico. Este mapa muestra la distribución del riesgo de incendios forestales en la cuenca del Río Coroico, ubicada en el departamento de La Paz, Bolivia. Las diferentes tonalidades en el mapa indican los niveles de riesgo de incendios…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_incendios_forestales_en_e0fe53edff96"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_incendios_forestales_en_e0fe53edff96)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_incendios_forestales_en_la_cuenca_coroi_2encn/metadata.json"
    title: "Metadatos de infospie:layer_riesgo_de_incendios_forestales_en_la_cuenca_coroi_2encn en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_incendios_forestales_en_la_cuenca_coroi_2encn/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgo de incendios forestales en la Cuenca Coroico"
    alt_label:
      - "infospie:layer_riesgo_de_incendios_forestales_en_la_cuenca_coroi_2encn"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_incendios_forestales_en_e0fe53edff96"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_incendios_forestales_en_e0fe53edff96/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 338889
      sha256: "c9bc08f437b69f62cd5bc73ac84471b746c7bc4a04edada57318126be0bab119"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_incendios_forestales_en_e0fe53edff96/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1458916
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_incendios_forestales_en_e0fe53edff96/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 204072
      sha256: "04394f4a72fa9a238879650eed2565c34b6709db90a200e7c688682458b6144f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_incendios_forestales_en_la_cuenca_coroi_2encn/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_incendios_forestales_en_la_cuenca_coroi_2encn/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_incendios_forestales_en_la_cuenca_coroi_2encn/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.53821, -16.413132, -67.227246, -15.102748]
---

# Riesgo de incendios forestales en la Cuenca Coroico

El mapa muestra el riesgo de incendios forestales en la Cuenca Coroico. Este mapa muestra la distribución del riesgo de incendios forestales en la cuenca del Río Coroico, ubicada en el departamento de La Paz, Bolivia. Las diferentes tonalidades en el mapa indican los niveles de riesgo de incendios forestales en cada municipio. Las áreas más oscuras representan zonas con mayor riesgo de incendios forestales, mientras que las áreas más claras indican un riesgo menor.El municipio de Teoponte tiene el mayor porcentaje de riesgo de incendios forestales con el 57% seguido de Tipuani con el 39%, mientras que los municipios con menor riesgo de deforestación son: Guanay con el 40% seguido de Coripata con el 47%.

## Ficha técnica

- **Capa original:** `infospie:layer_riesgo_de_incendios_forestales_en_la_cuenca_coroi_2encn`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_incendios_forestales_en_e0fe53edff96`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_incendios_forestales_en_e0fe53edff96)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 276
- **Extensión WGS84:** `[-68.53821, -16.413132, -67.227246, -15.102748]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_incendios_forestales_en_la_cuenca_coroi_2encn/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_incendios_forestales_en_e0fe53edff96) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_incendios_forestales_en_e0fe53edff96`).
[^metadata]: Metadatos de infospie:layer_riesgo_de_incendios_forestales_en_la_cuenca_coroi_2encn en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_incendios_forestales_en_la_cuenca_coroi_2encn/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_incendios_forestales_en_la_cuenca_coroi_2encn/datapackage.json`).
