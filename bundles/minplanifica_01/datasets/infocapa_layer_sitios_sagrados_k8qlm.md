---
type: "Dataset"
title: "layer_sitios_sagrados_k8qlm"
description: "Capa vectorial infocapa:layer_sitios_sagrados_k8qlm de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_sitios_sagrados_k8qlm"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_sitios_sagrados_k8qlm)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sitios_sagrados_k8qlm/metadata.json"
    title: "Metadatos de infocapa:layer_sitios_sagrados_k8qlm en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sitios_sagrados_k8qlm/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_sitios_sagrados_k8qlm"
    alt_label:
      - "infocapa:layer_sitios_sagrados_k8qlm"
      - "geodatosbolivia_minplanifica_infocapa_layer_sitios_sagrados_k8qlm"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_sitios_sagrados_k8qlm/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10136
      sha256: "82b34546fd943abd4e38bbc600a7456814dbf8844aa75476e588d03a1756065f"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_sitios_sagrados_k8qlm/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28852
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_sitios_sagrados_k8qlm/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25042
      sha256: "c064c529cc842df513e859969e0dcccac9d14b4809354b9f0ff10300a135b1ae"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sitios_sagrados_k8qlm/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sitios_sagrados_k8qlm/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sitios_sagrados_k8qlm/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.444179, -22.208272, -58.167942, -10.266713]
---

# layer_sitios_sagrados_k8qlm

Capa vectorial infocapa:layer_sitios_sagrados_k8qlm de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_sitios_sagrados_k8qlm`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_sitios_sagrados_k8qlm`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_sitios_sagrados_k8qlm)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 119
- **Extensión WGS84:** `[-69.444179, -22.208272, -58.167942, -10.266713]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sitios_sagrados_k8qlm/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_sitios_sagrados_k8qlm) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_sitios_sagrados_k8qlm`).
[^metadata]: Metadatos de infocapa:layer_sitios_sagrados_k8qlm en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sitios_sagrados_k8qlm/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sitios_sagrados_k8qlm/datapackage.json`).
