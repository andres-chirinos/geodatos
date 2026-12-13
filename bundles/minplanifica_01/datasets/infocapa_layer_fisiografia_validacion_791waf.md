---
type: "Dataset"
title: "layer_fisiografia_validacion_791waf"
description: "Capa vectorial infocapa:layer_fisiografia_validacion_791waf de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_fisiografia_validacion_791waf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_fisiografia_validacion_791waf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fisiografia_validacion_791waf/metadata.json"
    title: "Metadatos de infocapa:layer_fisiografia_validacion_791waf en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fisiografia_validacion_791waf/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_fisiografia_validacion_791waf"
    alt_label:
      - "infocapa:layer_fisiografia_validacion_791waf"
      - "geodatosbolivia_minplanifica_infocapa_layer_fisiografia_validacion_791waf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_fisiografia_validacion_791waf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13048145
      sha256: "53f5130b417f1297b83cd291b2f0168d4d23d1a49d16c47a060e75a1e0b0480f"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_fisiografia_validacion_791waf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 42771790
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_fisiografia_validacion_791waf/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2331968
      sha256: "3ee29559e8d88409b9e8bcc031af9ad2a21e46988bce48018f1fe75c9a198f4f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fisiografia_validacion_791waf/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fisiografia_validacion_791waf/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fisiografia_validacion_791waf/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640508, -22.90803, -57.452092, -9.654608]
---

# layer_fisiografia_validacion_791waf

Capa vectorial infocapa:layer_fisiografia_validacion_791waf de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_fisiografia_validacion_791waf`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_fisiografia_validacion_791waf`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_fisiografia_validacion_791waf)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 44
- **Extensión WGS84:** `[-69.640508, -22.90803, -57.452092, -9.654608]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fisiografia_validacion_791waf/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_fisiografia_validacion_791waf) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_fisiografia_validacion_791waf`).
[^metadata]: Metadatos de infocapa:layer_fisiografia_validacion_791waf en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fisiografia_validacion_791waf/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fisiografia_validacion_791waf/datapackage.json`).
