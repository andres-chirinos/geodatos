---
type: "Dataset"
title: "Coeficiente de Escorrentia por Unidad Hidrografica de Información (Balance Hidrico 1980-2020)"
description: "Los coeficientes de escorrentía por unidad hidrográfica en Bolivia representan la proporción de lluvia que, al caer sobre una Unidad hidrográfica, no se infiltra en el suelo ni es retenida por la vegetación, sino que fluye superficialmente hacia ríos y lagos. Este valor varía significativamente en…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_coeficiente_de_escorrentia_por_uni_4df472c48e86"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_coeficiente_de_escorrentia_por_uni_4df472c48e86)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_coeficiente_de_escorrentia_por_unidad_hidrografic_i81ns/metadata.json"
    title: "Metadatos de infospie:layer_coeficiente_de_escorrentia_por_unidad_hidrografic_i81ns en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_coeficiente_de_escorrentia_por_unidad_hidrografic_i81ns/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Coeficiente de Escorrentia por Unidad Hidrografica de Información (Balance Hidrico 1980-2020)"
    alt_label:
      - "infospie:layer_coeficiente_de_escorrentia_por_unidad_hidrografic_i81ns"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_coeficiente_de_escorrentia_por_uni_4df472c48e86"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_coeficiente_de_escorrentia_por_uni_4df472c48e86/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 24944127
      sha256: "af993574936ad9906087716744bb92c215026e95ce43549df2ab3efb55dac88e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_coeficiente_de_escorrentia_por_uni_4df472c48e86/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 84806675
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_coeficiente_de_escorrentia_por_uni_4df472c48e86/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3756661
      sha256: "0bd6c9e5db29114f82695c3a7c6f321d5c846cd1718eea47a310d177fa2edd17"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_coeficiente_de_escorrentia_por_unidad_hidrografic_i81ns/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_coeficiente_de_escorrentia_por_unidad_hidrografic_i81ns/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_coeficiente_de_escorrentia_por_unidad_hidrografic_i81ns/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.898048, -57.454434, -9.669633]
---

# Coeficiente de Escorrentia por Unidad Hidrografica de Información (Balance Hidrico 1980-2020)

Los coeficientes de escorrentía por unidad hidrográfica en Bolivia representan la proporción de lluvia que, al caer sobre una Unidad hidrográfica, no se infiltra en el suelo ni es retenida por la vegetación, sino que fluye superficialmente hacia ríos y lagos. Este valor varía significativamente en el territorio boliviano debido a factores como el tipo de suelo, la pendiente del terreno, la cobertura vegetal y el clima. El mapa muestra el Coeficiente de escorrentia (%) para el periodo hidrológico 1980-2020. Se puede apreciar que en la Macrocuenca Endorreica el coeficiente de escorrentía (%) es bajo ubicándose entre 3 Y 14% con un promedio cercano al 8%. Por su parte, en la Macrocuenca Amazónica el coeficiente de escorrentía (%) es más bien alto con valores entre 3 y 60% con un promedio cercano al 35%. Finalmente, en la Macrocuenca de La Plata el coeficiente de escorrentía (%) varía entre 6 y 46% con un promedio aproximado del 24%.

## Ficha técnica

- **Capa original:** `infospie:layer_coeficiente_de_escorrentia_por_unidad_hidrografic_i81ns`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_coeficiente_de_escorrentia_por_uni_4df472c48e86`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_coeficiente_de_escorrentia_por_uni_4df472c48e86)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 804
- **Extensión WGS84:** `[-69.644412, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_coeficiente_de_escorrentia_por_unidad_hidrografic_i81ns/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_coeficiente_de_escorrentia_por_uni_4df472c48e86) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_coeficiente_de_escorrentia_por_uni_4df472c48e86`).
[^metadata]: Metadatos de infospie:layer_coeficiente_de_escorrentia_por_unidad_hidrografic_i81ns en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_coeficiente_de_escorrentia_por_unidad_hidrografic_i81ns/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_coeficiente_de_escorrentia_por_unidad_hidrografic_i81ns/datapackage.json`).
