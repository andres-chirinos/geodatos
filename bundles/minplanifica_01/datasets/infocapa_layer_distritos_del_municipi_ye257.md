---
type: "Dataset"
title: "layer_distritos_del_municipi_ye257"
description: "Capa vectorial infocapa:layer_distritos_del_municipi_ye257 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_distritos_del_municipi_ye257"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_distritos_del_municipi_ye257)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_distritos_del_municipi_ye257/metadata.json"
    title: "Metadatos de infocapa:layer_distritos_del_municipi_ye257 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_distritos_del_municipi_ye257/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_distritos_del_municipi_ye257"
    alt_label:
      - "infocapa:layer_distritos_del_municipi_ye257"
      - "geodatosbolivia_minplanifica_infocapa_layer_distritos_del_municipi_ye257"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_distritos_del_municipi_ye257/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7738
      sha256: "33205a662774244d143cc6984567b5ff521e184635a5334047afced3d8111a60"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_distritos_del_municipi_ye257/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14327
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_distritos_del_municipi_ye257/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21551
      sha256: "659b25f884c4035f23e31b222ff4a48b6650f2aaab43d774a46a0f3a7750de5a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_distritos_del_municipi_ye257/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_distritos_del_municipi_ye257/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_distritos_del_municipi_ye257/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.539763, -20.053975, -63.509732, -20.001136]
---

# layer_distritos_del_municipi_ye257

Capa vectorial infocapa:layer_distritos_del_municipi_ye257 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_distritos_del_municipi_ye257`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_distritos_del_municipi_ye257`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_distritos_del_municipi_ye257)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-63.539763, -20.053975, -63.509732, -20.001136]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_distritos_del_municipi_ye257/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_distritos_del_municipi_ye257) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_distritos_del_municipi_ye257`).
[^metadata]: Metadatos de infocapa:layer_distritos_del_municipi_ye257 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_distritos_del_municipi_ye257/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_distritos_del_municipi_ye257/datapackage.json`).
