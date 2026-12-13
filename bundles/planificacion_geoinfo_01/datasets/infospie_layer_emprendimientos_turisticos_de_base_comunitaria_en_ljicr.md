---
type: "Dataset"
title: "Emprendimientos Turísticos de Base Comunitaria en Bolivia"
description: "El mapa muestra los emprendimientos turísticos comunitarios existentes a nivel nacional, destacando su distribución geográfica y facilitando la identificación de áreas de interés para el turismo sostenible en comunidades."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_emprendimientos_turisticos_de_base_96cbb3ee7a63"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_emprendimientos_turisticos_de_base_96cbb3ee7a63)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_emprendimientos_turisticos_de_base_comunitaria_en_ljicr/metadata.json"
    title: "Metadatos de infospie:layer_emprendimientos_turisticos_de_base_comunitaria_en_ljicr en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_emprendimientos_turisticos_de_base_comunitaria_en_ljicr/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Emprendimientos Turísticos de Base Comunitaria en Bolivia"
    alt_label:
      - "infospie:layer_emprendimientos_turisticos_de_base_comunitaria_en_ljicr"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_emprendimientos_turisticos_de_base_96cbb3ee7a63"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_emprendimientos_turisticos_de_base_96cbb3ee7a63/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4487
      sha256: "ead7b5f2f36c3748895562e6e183e1b916468dabc668355e6809668770774d96"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_emprendimientos_turisticos_de_base_96cbb3ee7a63/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9972
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_emprendimientos_turisticos_de_base_96cbb3ee7a63/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19690
      sha256: "c1f18d53331ef2852ea1d5ff711cf7962464dff930facee081befbec1600f851"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_emprendimientos_turisticos_de_base_comunitaria_en_ljicr/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_emprendimientos_turisticos_de_base_comunitaria_en_ljicr/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_emprendimientos_turisticos_de_base_comunitaria_en_ljicr/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.039043, -21.77741, -64.915058, -14.42306]
---

# Emprendimientos Turísticos de Base Comunitaria en Bolivia

El mapa muestra los emprendimientos turísticos comunitarios existentes a nivel nacional, destacando su distribución geográfica y facilitando la identificación de áreas de interés para el turismo sostenible en comunidades.

## Ficha técnica

- **Capa original:** `infospie:layer_emprendimientos_turisticos_de_base_comunitaria_en_ljicr`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_emprendimientos_turisticos_de_base_96cbb3ee7a63`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_emprendimientos_turisticos_de_base_96cbb3ee7a63)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 30
- **Extensión WGS84:** `[-69.039043, -21.77741, -64.915058, -14.42306]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_emprendimientos_turisticos_de_base_comunitaria_en_ljicr/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_emprendimientos_turisticos_de_base_96cbb3ee7a63) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_emprendimientos_turisticos_de_base_96cbb3ee7a63`).
[^metadata]: Metadatos de infospie:layer_emprendimientos_turisticos_de_base_comunitaria_en_ljicr en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_emprendimientos_turisticos_de_base_comunitaria_en_ljicr/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_emprendimientos_turisticos_de_base_comunitaria_en_ljicr/datapackage.json`).
