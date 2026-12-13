---
type: "Dataset"
title: "Cultivos caña de azúcar en Bermejo y Padcaya - Tarija"
description: "El mapa muestra las estimaciones de superficie de cultivos priorizados de caña de Azúcar en Bermejo y Padcaya a través de un análisis multicriterio, elaborado por el Observatorio Agroambiental y Productivo - OAP"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_bermejo_f61dab14bf3e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_bermejo_f61dab14bf3e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_cana_de_azucar_en_bermejo_y_padcaya_tar_q23y5l/metadata.json"
    title: "Metadatos de infospie:layer_cultivos_cana_de_azucar_en_bermejo_y_padcaya__tar_q23y5l en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_cana_de_azucar_en_bermejo_y_padcaya_tar_q23y5l/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cultivos caña de azúcar en Bermejo y Padcaya - Tarija"
    alt_label:
      - "infospie:layer_cultivos_cana_de_azucar_en_bermejo_y_padcaya__tar_q23y5l"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_bermejo_f61dab14bf3e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_bermejo_f61dab14bf3e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 226415
      sha256: "c71c93c6defbe3106583981876a966a2e7336ac26a088d2cb70245c469c2de50"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_bermejo_f61dab14bf3e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 482572
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_bermejo_f61dab14bf3e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 129105
      sha256: "c9270a6245b41879bf965f943e3b5891cd08dceb878d32fb492d7d62bee16897"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_cana_de_azucar_en_bermejo_y_padcaya_tar_q23y5l/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_cana_de_azucar_en_bermejo_y_padcaya_tar_q23y5l/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_cana_de_azucar_en_bermejo_y_padcaya_tar_q23y5l/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.450908, -22.8742, -64.103359, -22.339995]
---

# Cultivos caña de azúcar en Bermejo y Padcaya - Tarija

El mapa muestra las estimaciones de superficie de cultivos priorizados de  caña de Azúcar en Bermejo y Padcaya a través de un análisis multicriterio, elaborado por el Observatorio Agroambiental y Productivo - OAP

## Ficha técnica

- **Capa original:** `infospie:layer_cultivos_cana_de_azucar_en_bermejo_y_padcaya__tar_q23y5l`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_bermejo_f61dab14bf3e`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_bermejo_f61dab14bf3e)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-64.450908, -22.8742, -64.103359, -22.339995]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_cana_de_azucar_en_bermejo_y_padcaya_tar_q23y5l/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_bermejo_f61dab14bf3e) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_bermejo_f61dab14bf3e`).
[^metadata]: Metadatos de infospie:layer_cultivos_cana_de_azucar_en_bermejo_y_padcaya__tar_q23y5l en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_cana_de_azucar_en_bermejo_y_padcaya_tar_q23y5l/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_cana_de_azucar_en_bermejo_y_padcaya_tar_q23y5l/datapackage.json`).
