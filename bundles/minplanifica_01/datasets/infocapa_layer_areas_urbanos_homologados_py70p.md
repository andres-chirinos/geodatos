---
type: "Dataset"
title: "layer_areas_urbanos_homologados_py70p"
description: "Capa vectorial infocapa:layer_areas_urbanos_homologados_py70p de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "minplanifica"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_py70p"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_py70p)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanos_homologados_py70p/metadata.json"
    title: "Metadatos de infocapa:layer_areas_urbanos_homologados_py70p en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanos_homologados_py70p/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_areas_urbanos_homologados_py70p"
    alt_label:
      - "infocapa:layer_areas_urbanos_homologados_py70p"
      - "geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_py70p"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_py70p/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 583516
      sha256: "252fd70c603604f68c5ca56b75ffdaea776ce7dbb370ff87f1052644fce6442f"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_py70p/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1228841
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_py70p/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 71639
      sha256: "7d41a82fef21fd65b2f577a5db37388cf63219b94c238014d9ef29013f625f84"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/minplanifica.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanos_homologados_py70p/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanos_homologados_py70p/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanos_homologados_py70p/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.014098, -22.780479, -57.696845, -10.199783]
---

# layer_areas_urbanos_homologados_py70p

Capa vectorial infocapa:layer_areas_urbanos_homologados_py70p de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_areas_urbanos_homologados_py70p`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_py70p`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_py70p)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 296
- **Extensión WGS84:** `[-66.014098, -22.780479, -57.696845, -10.199783]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanos_homologados_py70p/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_py70p) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_areas_urbanos_homologados_py70p`).
[^metadata]: Metadatos de infocapa:layer_areas_urbanos_homologados_py70p en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanos_homologados_py70p/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_urbanos_homologados_py70p/datapackage.json`).
