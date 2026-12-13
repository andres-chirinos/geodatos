---
type: "Dataset"
title: "layer_pio_de_camiri__ptdi_b4a4r"
description: "Capa vectorial infocapa:layer_pio_de_camiri__ptdi_b4a4r de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_pio_de_camiri_ptdi_b4a4r"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_pio_de_camiri_ptdi_b4a4r)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pio_de_camiri_ptdi_b4a4r/metadata.json"
    title: "Metadatos de infocapa:layer_pio_de_camiri__ptdi_b4a4r en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pio_de_camiri_ptdi_b4a4r/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_pio_de_camiri__ptdi_b4a4r"
    alt_label:
      - "infocapa:layer_pio_de_camiri__ptdi_b4a4r"
      - "geodatosbolivia_minplanifica_infocapa_layer_pio_de_camiri_ptdi_b4a4r"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_pio_de_camiri_ptdi_b4a4r/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15581
      sha256: "05369a577d7e3e73bb3c909cc43a9409d08e74fb44d8c1def8f9e63bddf8306f"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_pio_de_camiri_ptdi_b4a4r/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 42798
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_pio_de_camiri_ptdi_b4a4r/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26727
      sha256: "a4d3a28fac400e7f3c00c12a38f192feb254aaf3f3f18deb027c1f084c2aa47c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pio_de_camiri_ptdi_b4a4r/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pio_de_camiri_ptdi_b4a4r/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pio_de_camiri_ptdi_b4a4r/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.539112, -20.053544, -63.509353, -20.013498]
---

# layer_pio_de_camiri__ptdi_b4a4r

Capa vectorial infocapa:layer_pio_de_camiri__ptdi_b4a4r de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_pio_de_camiri__ptdi_b4a4r`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_pio_de_camiri_ptdi_b4a4r`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_pio_de_camiri_ptdi_b4a4r)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 37
- **Extensión WGS84:** `[-63.539112, -20.053544, -63.509353, -20.013498]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pio_de_camiri_ptdi_b4a4r/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_pio_de_camiri_ptdi_b4a4r) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_pio_de_camiri_ptdi_b4a4r`).
[^metadata]: Metadatos de infocapa:layer_pio_de_camiri__ptdi_b4a4r en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pio_de_camiri_ptdi_b4a4r/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pio_de_camiri_ptdi_b4a4r/datapackage.json`).
