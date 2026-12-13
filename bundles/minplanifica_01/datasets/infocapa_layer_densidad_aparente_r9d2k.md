---
type: "Dataset"
title: "layer_densidad_aparente_r9d2k"
description: "Capa vectorial infocapa:layer_densidad_aparente_r9d2k de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_densidad_aparente_r9d2k"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_densidad_aparente_r9d2k)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_densidad_aparente_r9d2k/metadata.json"
    title: "Metadatos de infocapa:layer_densidad_aparente_r9d2k en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_densidad_aparente_r9d2k/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_densidad_aparente_r9d2k"
    alt_label:
      - "infocapa:layer_densidad_aparente_r9d2k"
      - "geodatosbolivia_minplanifica_infocapa_layer_densidad_aparente_r9d2k"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_densidad_aparente_r9d2k/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11180436
      sha256: "d92935ecda05331f43048d103ccc3b72cd7169e13a058a05aa01b2561315c485"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_densidad_aparente_r9d2k/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 40675445
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_densidad_aparente_r9d2k/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6300486
      sha256: "8729ccf65deaee7e164197ff0aa4de148a563f1242d425d7ed6876e104dab2ff"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_densidad_aparente_r9d2k/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_densidad_aparente_r9d2k/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_densidad_aparente_r9d2k/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645084, -22.904238, -57.454434, -9.673519]
---

# layer_densidad_aparente_r9d2k

Capa vectorial infocapa:layer_densidad_aparente_r9d2k de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_densidad_aparente_r9d2k`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_densidad_aparente_r9d2k`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_densidad_aparente_r9d2k)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1222
- **Extensión WGS84:** `[-69.645084, -22.904238, -57.454434, -9.673519]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_densidad_aparente_r9d2k/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_densidad_aparente_r9d2k) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_densidad_aparente_r9d2k`).
[^metadata]: Metadatos de infocapa:layer_densidad_aparente_r9d2k en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_densidad_aparente_r9d2k/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_densidad_aparente_r9d2k/datapackage.json`).
