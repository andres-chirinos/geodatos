---
type: "Dataset"
title: "Precipitación Anual por Unidad Hidrografica (Balance Hidrico 1980-2020)"
description: "El mapa muestra la precipitación media multianual para el periodo hidrológico 1980-2020. Se puede observar un patrón espacial creciente en sentido suroeste a noreste donde los valores mínimos se localizan en la zona sur de la Cordillera Oriental y el Altiplano con valores entre 200 y 500 mm año-1,…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_precipitacion_anual_por_unidad_hid_3cbdbce8421c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_precipitacion_anual_por_unidad_hid_3cbdbce8421c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_precipitacion_anual_por_unidad_hidrografica_balan_0gxwo/metadata.json"
    title: "Metadatos de infospie:layer_precipitacion_anual_por_unidad_hidrografica_balan_0gxwo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_precipitacion_anual_por_unidad_hidrografica_balan_0gxwo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Precipitación Anual por Unidad Hidrografica (Balance Hidrico 1980-2020)"
    alt_label:
      - "infospie:layer_precipitacion_anual_por_unidad_hidrografica_balan_0gxwo"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_precipitacion_anual_por_unidad_hid_3cbdbce8421c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_precipitacion_anual_por_unidad_hid_3cbdbce8421c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 24948434
      sha256: "67ce80add0995a9e7d399e25e68aa5581d0fbc51b0bcabfadb6876c0e4bfbb23"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_precipitacion_anual_por_unidad_hid_3cbdbce8421c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 84812042
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_precipitacion_anual_por_unidad_hid_3cbdbce8421c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3739695
      sha256: "d9bacb69db8ea17bdff26a985adc6d47c6b1f7bca7ce28abcb0e3121547b9c8e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_precipitacion_anual_por_unidad_hidrografica_balan_0gxwo/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_precipitacion_anual_por_unidad_hidrografica_balan_0gxwo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_precipitacion_anual_por_unidad_hidrografica_balan_0gxwo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.898048, -57.454434, -9.669633]
---

# Precipitación Anual por Unidad Hidrografica (Balance Hidrico 1980-2020)

El mapa muestra la precipitación media multianual para el periodo hidrológico 1980-2020. Se puede observar un patrón espacial creciente en sentido suroeste a noreste donde los valores mínimos se localizan en la zona sur de la Cordillera Oriental y el Altiplano con valores entre 200 y 500 mm año-1, la región sur del Salar de Uyuni en la zona limítrofe con Chile y Argentina se registran potencialmente los valores de precipitación más bajos de toda la superficie nacional [menor a 200 mm año-1], siendo esta región al mismo tiempo, la región con mayor grado de incertidumbre en la regionalización de la precipitación debido a la carencia de estaciones. Los valores máximos de precipitación ocurren en la zona del valle bajo de Cochabamba (Santa Rosa del Chapare) con valores por encima de los 2500 mm año-1.

## Ficha técnica

- **Capa original:** `infospie:layer_precipitacion_anual_por_unidad_hidrografica_balan_0gxwo`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_precipitacion_anual_por_unidad_hid_3cbdbce8421c`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_precipitacion_anual_por_unidad_hid_3cbdbce8421c)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 804
- **Extensión WGS84:** `[-69.644412, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_precipitacion_anual_por_unidad_hidrografica_balan_0gxwo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_precipitacion_anual_por_unidad_hid_3cbdbce8421c) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_precipitacion_anual_por_unidad_hid_3cbdbce8421c`).
[^metadata]: Metadatos de infospie:layer_precipitacion_anual_por_unidad_hidrografica_balan_0gxwo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_precipitacion_anual_por_unidad_hidrografica_balan_0gxwo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_precipitacion_anual_por_unidad_hidrografica_balan_0gxwo/datapackage.json`).
