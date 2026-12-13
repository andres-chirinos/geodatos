---
type: "Dataset"
title: "Zonas Afectadas por Inundaciones (2008)"
description: "El mapa presenta las áreas y predios afectados por las inundaciones causadas por el fenómeno de la Niña en el periodo 2007 - 2008."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_afectadas_por_inundaciones_2008_xilfz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_afectadas_por_inundaciones_2008_xilfz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_afectadas_por_inundaciones_2008_xilfz/metadata.json"
    title: "Metadatos de infospie:layer_zonas_afectadas_por_inundaciones_2008_xilfz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_afectadas_por_inundaciones_2008_xilfz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonas Afectadas por Inundaciones (2008)"
    alt_label:
      - "infospie:layer_zonas_afectadas_por_inundaciones_2008_xilfz"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_afectadas_por_inundaciones_2008_xilfz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_afectadas_por_inundaciones_2008_xilfz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1012859
      sha256: "18380b55eee385e108cabc5e6c0069b0d4992a627ae39b74fefbea3daaf4770a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_afectadas_por_inundaciones_2008_xilfz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3017866
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_afectadas_por_inundaciones_2008_xilfz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 231634
      sha256: "7f7decbcca3722e2a19254bbaa05d8d9fdbc7487fa33f25647c82528305521d1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_afectadas_por_inundaciones_2008_xilfz/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_afectadas_por_inundaciones_2008_xilfz/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_afectadas_por_inundaciones_2008_xilfz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.620036, -18.93805, -61.177402, -11.706678]
---

# Zonas Afectadas por Inundaciones (2008)

El mapa presenta las áreas y predios afectados por las inundaciones causadas por el fenómeno de la Niña en el periodo 2007 - 2008.

## Ficha técnica

- **Capa original:** `infospie:layer_zonas_afectadas_por_inundaciones_2008_xilfz`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_afectadas_por_inundaciones_2008_xilfz`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_afectadas_por_inundaciones_2008_xilfz)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 90
- **Extensión WGS84:** `[-67.620036, -18.93805, -61.177402, -11.706678]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_afectadas_por_inundaciones_2008_xilfz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_afectadas_por_inundaciones_2008_xilfz) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_afectadas_por_inundaciones_2008_xilfz`).
[^metadata]: Metadatos de infospie:layer_zonas_afectadas_por_inundaciones_2008_xilfz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_afectadas_por_inundaciones_2008_xilfz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_afectadas_por_inundaciones_2008_xilfz/datapackage.json`).
