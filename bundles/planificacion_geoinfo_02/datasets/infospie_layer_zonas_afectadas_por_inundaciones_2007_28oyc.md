---
type: "Dataset"
title: "Zonas Afectadas por Inundaciones (2007)"
description: "El presente mapa muestra las zonas afectadas por inundaciones en la cuenca del río Mamoré y sus afluentes, especialmente causados por efectos del Fenómeno del niño."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_afectadas_por_inundaciones_2007_28oyc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_afectadas_por_inundaciones_2007_28oyc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_afectadas_por_inundaciones_2007_28oyc/metadata.json"
    title: "Metadatos de infospie:layer_zonas_afectadas_por_inundaciones_2007_28oyc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_afectadas_por_inundaciones_2007_28oyc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonas Afectadas por Inundaciones (2007)"
    alt_label:
      - "infospie:layer_zonas_afectadas_por_inundaciones_2007_28oyc"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_afectadas_por_inundaciones_2007_28oyc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_afectadas_por_inundaciones_2007_28oyc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 857256
      sha256: "053b6612ee3f83c7b3a565c0705b3673a3ae7abb0e5fbe48be6f786bb7d65648"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_afectadas_por_inundaciones_2007_28oyc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2601287
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_afectadas_por_inundaciones_2007_28oyc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 195229
      sha256: "3672eeb84e132a00c4ca7581590519c7fe5791b7cba0c61a4684227af8aca920"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_afectadas_por_inundaciones_2007_28oyc/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_afectadas_por_inundaciones_2007_28oyc/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_afectadas_por_inundaciones_2007_28oyc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.931156, -18.059975, -62.614086, -11.706137]
---

# Zonas Afectadas por Inundaciones (2007)

El presente mapa muestra las zonas afectadas por inundaciones en la cuenca del río Mamoré y sus afluentes, especialmente causados por efectos del Fenómeno del niño.

## Ficha técnica

- **Capa original:** `infospie:layer_zonas_afectadas_por_inundaciones_2007_28oyc`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_afectadas_por_inundaciones_2007_28oyc`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_afectadas_por_inundaciones_2007_28oyc)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 36
- **Extensión WGS84:** `[-66.931156, -18.059975, -62.614086, -11.706137]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_afectadas_por_inundaciones_2007_28oyc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_afectadas_por_inundaciones_2007_28oyc) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_afectadas_por_inundaciones_2007_28oyc`).
[^metadata]: Metadatos de infospie:layer_zonas_afectadas_por_inundaciones_2007_28oyc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_afectadas_por_inundaciones_2007_28oyc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_afectadas_por_inundaciones_2007_28oyc/datapackage.json`).
