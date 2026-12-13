---
type: "Dataset"
title: "layer_sdfghjkl_1j9sb"
description: "Capa vectorial infocapa:layer_sdfghjkl_1j9sb de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_sdfghjkl_1j9sb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_sdfghjkl_1j9sb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdfghjkl_1j9sb/metadata.json"
    title: "Metadatos de infocapa:layer_sdfghjkl_1j9sb en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdfghjkl_1j9sb/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_sdfghjkl_1j9sb"
    alt_label:
      - "infocapa:layer_sdfghjkl_1j9sb"
      - "geodatosbolivia_minplanifica_infocapa_layer_sdfghjkl_1j9sb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_sdfghjkl_1j9sb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2449641
      sha256: "2178ba0a6a863e93d8a8d051eca4276b35ae2385cd89849fdebed0a5bbeba8b2"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_sdfghjkl_1j9sb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5768051
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_sdfghjkl_1j9sb/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 212714
      sha256: "691b126766416aff86089206766cc3c97b0adbb9d1b637103ff472fc19e2d485"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdfghjkl_1j9sb/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdfghjkl_1j9sb/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdfghjkl_1j9sb/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.287287, -22.077366, -63.418764, -10.76544]
---

# layer_sdfghjkl_1j9sb

Capa vectorial infocapa:layer_sdfghjkl_1j9sb de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_sdfghjkl_1j9sb`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_sdfghjkl_1j9sb`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_sdfghjkl_1j9sb)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 223
- **Extensión WGS84:** `[-69.287287, -22.077366, -63.418764, -10.76544]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdfghjkl_1j9sb/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_sdfghjkl_1j9sb) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_sdfghjkl_1j9sb`).
[^metadata]: Metadatos de infocapa:layer_sdfghjkl_1j9sb en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdfghjkl_1j9sb/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdfghjkl_1j9sb/datapackage.json`).
